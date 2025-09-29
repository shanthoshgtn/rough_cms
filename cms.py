from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Sum
from django.http import JsonResponse
from datetime import date, datetime, time
from django.utils import timezone
from django.db.utils import DataError
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from django.db.models import ObjectDoesNotExist 
import json
from .models import CmsMasMemenu, Users 
from .views import *
from django.db import IntegrityError 
from django.core.serializers.json import DjangoJSONEncoder
from .models import (
    CmsEntDeddetails, CmsEntGuest, CmsEntManual, CmsMasCantime, CmsMasMachine, CmsMasMealtype, CmsRdata, CmsMasMemenu, CmsMasGuestcatg,
)

# ----------- CMS MAIN ----------- #

# ----------- CMS DASHBOARD ----------- #
def canteen_dashboard(request):
    today = datetime.today().date()
    # Default to unit '1' if not specified in the URL query parameters
    selected_unit = request.GET.get("unit", "1")
    meal_types = CmsMasMealtype.objects.all()
    # Hostellers count is hardcoded to 50 as per your requirement
    hostellers_count = 50

    # ---------------- Helper Functions ---------------- #
    def get_unit_empids(unit):
        # This logic now dynamically finds all employees with entries today, 
        # ensuring your dummy data displays.
        today = datetime.today().date()
        
        # 1. Get all unique EmpIDs from CmsEntDeddetails for today
        ded_ids = CmsEntDeddetails.objects.filter(deddate=today).values_list('empid', flat=True).distinct()
        
        # 2. Get all unique EmpIDs from CmsEntManual for today
        manual_ids = CmsEntManual.objects.filter(deddate=today).values_list('empid', flat=True).distinct()
        
        # 3. Combine both lists and remove duplicates
        all_current_empids = list(set(list(ded_ids) + list(manual_ids)))
    
        # If no data is found, return [-1]. This is safe because 'empid__in=[-1]' 
        # guarantees no results will be returned, which is correct when there is no data.
        if not all_current_empids:
            return [-1] 

        return all_current_empids

    # ---------------- FUNCTION CALL MOVED HERE ---------------- 
    # This line MUST be outside the function definition but inside canteen_dashboard
    unit_empids = get_unit_empids(selected_unit)

    def get_stats(model, meal_id, is_guest=False):
        filters = {"deddate": today, "mtypeid": meal_id}
        
        # Apply the unit/empid filter for Dayscholars (non-guests)
        if not is_guest:
            filters["empid__in"] = unit_empids

        agg = model.objects.filter(**filters).aggregate(
            qty=Sum("mqty"), amount=Sum("mamount")
        )
        # Use 'mqty' and 'mamount' field names for aggregation as per common usage in CMS models.
        return agg["qty"] or 0, agg["amount"] or 0

    # ---------------- Cards Logic ---------------- #
    # Initialize card variables (used for displaying overall meal counts on cards)
    breakfast_hostellers = 0
    breakfast_dayscholars = 0
    breakfast_guests = 0
    lunch_hostellers = 0
    lunch_dayscholars = 0
    lunch_guests = 0
    dinner_hostellers = 0
    dinner_dayscholars = 0
    dinner_guests = 0

    # Loop through each meal type to populate the card counts
    for meal in meal_types:
        meal_id = meal.mtypeid
        meal_name = meal.mtype

        # Dayscholar data comes from two tables (e.g., Deduction and Manual)
        d_qty, _ = get_stats(CmsEntDeddetails, meal_id)
        m_qty, _ = get_stats(CmsEntManual, meal_id)
        g_qty, _ = get_stats(CmsEntGuest, meal_id, is_guest=True)

        dayscholars_qty = d_qty + m_qty

        # Assign quantities to the correct meal card variable
        if meal_name == "Breakfast":
            breakfast_hostellers = hostellers_count
            breakfast_dayscholars = dayscholars_qty
            breakfast_guests = g_qty
        elif meal_name == "Lunch":
            lunch_hostellers = hostellers_count
            lunch_dayscholars = dayscholars_qty
            lunch_guests = g_qty
        elif meal_name == "Dinner":
            dinner_hostellers = hostellers_count
            dinner_dayscholars = dayscholars_qty
            dinner_guests = g_qty

    # ---------------- Meal Details Table & Overall Summary Logic ---------------- #
    meal_details = []
    overall_summary = []
    total_qty_all = 0
    total_amt_all = 0

    for meal in meal_types:
        meal_id = meal.mtypeid

        # 1. Fetch Dayscholar and Guest data
        # Dayscholars: Sum of Deduction (d_) and Manual (m_) entries
        d_qty, d_amt = get_stats(CmsEntDeddetails, meal_id)
        m_qty, m_amt = get_stats(CmsEntManual, meal_id)
        # Guests
        g_qty, g_amt = get_stats(CmsEntGuest, meal_id, is_guest=True)

        dayscholars_qty = d_qty + m_qty
        dayscholars_amt = d_amt + m_amt
        
        # 2. Calculate Hostellers amount based on Dayscholar average rate
        avg_rate = (dayscholars_amt / dayscholars_qty) if dayscholars_qty else 0
        hostellers_amt = hostellers_count * avg_rate

        # 3. Populate Meal Details Table Data (Row by Row)
        meal_details.append({
            "meal_type": meal.mtype,
            "category": "Dayscholars",
            "quantity": dayscholars_qty,
            "amount": dayscholars_amt,
        })
        meal_details.append({
            "meal_type": meal.mtype,
            "category": "Guests",
            "quantity": g_qty,
            "amount": g_amt,
        })
        meal_details.append({
            "meal_type": meal.mtype,
            "category": "Hostellers",
            "quantity": hostellers_count, # <-- Hostellers Quantity
            "amount": hostellers_amt,
        })

        # 4. Calculate Summary Totals for this Meal Type
        total_qty = hostellers_count + dayscholars_qty + g_qty # <-- Hostellers added to total
        total_amt = dayscholars_amt + g_amt + hostellers_amt

        overall_summary.append({
            "meal": meal.mtype,
            "quantity": total_qty,
            "amount": total_amt,
        })

        # 5. Calculate Grand Totals (Total of all meals)
        total_qty_all += total_qty
        total_amt_all += total_amt

    # ---------------- Context for Template ---------------- #
    context = {
        "meal_types": meal_types,
        "selected_unit": selected_unit,
        "hostellers_count": hostellers_count,
        # Card data
        "breakfast_hostellers": breakfast_hostellers,
        "breakfast_dayscholars": breakfast_dayscholars,
        "breakfast_guests": breakfast_guests,
        "lunch_hostellers": lunch_hostellers,
        "lunch_dayscholars": lunch_dayscholars,
        "lunch_guests": lunch_guests,
        "dinner_hostellers": dinner_hostellers,
        "dinner_dayscholars": dinner_dayscholars,
        "dinner_guests": dinner_guests,
        # Table data
        "meal_details": meal_details,
        "overall_summary": overall_summary,
        # Grand totals (used in the table footer)
        "total_qty": total_qty_all,
        "total_amount": total_amt_all,
        "categories": ["Dayscholars", "Guests", "Hostellers"],
    }

    return render(request, "cms/canteen_dashboard.html", context)
#Dashboard views ends here
    
    
def filter_meal_details(request):
    mealtype = request.GET.get("mealtype")
    category = request.GET.get("category")

    # Determine model
    if category == "Guests":
        query = CmsEntGuest.objects.all()
    elif category == "Manual":
        query = CmsEntManual.objects.all()
    else:
        query = CmsEntDeddetails.objects.all()

    # Filter by mealtype
    if mealtype:
        meal = CmsMasMealtype.objects.filter(mtype=mealtype).first()
        if meal:
            query = query.filter(mtypeid=meal.mtypeid)

    results = query.values("mtypeid").annotate(
        quantity=Sum("mqty"),
        amount=Sum("mamount")
    )

    data = []
    for r in results:
        meal = CmsMasMealtype.objects.get(pk=r["mtypeid"])
        data.append({
            "meal_type": meal.mtype,
            "category": category or "All",
            "quantity": r["quantity"] or 0,
            "amount": r["amount"] or 0,
        })

    return JsonResponse({"data": data})

def canteen_masters_home(request):
    return render(request, "cms/canteen_masters_home.html")

# --- 1. Meal Master View (Initial GET using traditional ORM) ---
@login_required_custom
def meal_master(request):
    user_id=request.session.get("user_id")
    meal_list = []
    try:
        # FIX 1: Removed 'sortorder' from order_by as it is no longer in the model.
        meals_qs = CmsMasMealtype.objects.filter(isactive=True).order_by('mtypeid')
        
        # 2. Iterate and join with CmsMasCantime
        for meal in meals_qs:
            # Attempt to find the corresponding time entry
            cantime_entry = CmsMasCantime.objects.filter(mtypeid=meal.mtypeid).first()
            
            # Data structure for the template
            meal_data = {
                'mtypeid': meal.mtypeid,
                'mtype': meal.mtype,
                'shortname': meal.shortname,
                'mrate': meal.mrate,
                
                # Time data defaults to '00:00' if not found
                'starttime': cantime_entry.starttime if cantime_entry and cantime_entry.starttime else None,
                'endtime': cantime_entry.endtime if cantime_entry and cantime_entry.endtime else None,
                'cantimeid': cantime_entry.cantimeid if cantime_entry else None,
            }
            
            meal_list.append(meal_data)

    except Exception as e:
        # If data fetching fails, print the error for debugging
        print(f"Error fetching Meal Master data: {e}")
        meal_list = []
        
    context = {
        'meals': meal_list,
        'title': 'Meal Master' 
    }
    
    return render(request, "cms/meal_master.html", context)


# --- 2. Meal Master API Endpoint (Save/Update/Create - FIX: Removed 'sortorder' logic) ---
@csrf_exempt
@require_POST
@login_required_custom
def meal_master_api(request):
    user_id=request.session.get("user_id")
    try:
        data = json.loads(request.body.decode('utf-8'))
        action = data.get('action')
        user_name = getattr(request.user, 'username', 'system')
        
        # --- DELETE LOGIC (Permanent Deletion) ---
        if action == 'delete':
            meal_ids = data.get('ids', [])
            if meal_ids:
                # 1. Hard Delete CmsMasCantime entries (must be first)
                cantime_deleted_count, _ = CmsMasCantime.objects.filter(mtypeid__in=meal_ids).delete()
                
                # 2. Hard Delete CmsMasMealtype entries
                mealtype_deleted_count, _ = CmsMasMealtype.objects.filter(mtypeid__in=meal_ids).delete()
                
                return JsonResponse({
                    'status': 'success', 
                    'message': f'Successfully deleted {mealtype_deleted_count} meal type(s) and {cantime_deleted_count} associated time entr(y/ies) permanently.'
                }, status=200)

        # --- SAVE/UPDATE/CREATE LOGIC ---
        elif action == 'save':
            meal_id = data.get('mtypeid')
            
            # Data from Frontend
            new_mtype = data.get('mtype')
            new_shortname = data.get('shortname', '')
            new_mrate = data.get('mrate')
            new_starttime_str = data.get('starttime')
            new_endtime_str = data.get('endtime')
            
            if not all([new_mtype, new_mrate, new_starttime_str, new_endtime_str]):
                return JsonResponse({'status': 'error', 'message': 'All meal details (Type, Rate, Start Time, End Time) are required.'}, status=400)

            # Ensure rate is a valid non-negative number (0 is acceptable)
            try:
                new_mrate_float = float(new_mrate)
                if new_mrate_float < 0:
                    return JsonResponse({'status': 'error', 'message': 'Meal rate cannot be negative.'}, status=400)
            except ValueError:
                return JsonResponse({'status': 'error', 'message': 'Meal rate must be a valid number.'}, status=400)
                
            # Convert time strings (HH:MM) to Python time objects
            new_starttime = datetime.strptime(new_starttime_str, '%H:%M').time()
            new_endtime = datetime.strptime(new_endtime_str, '%H:%M').time()
            
            
            # --- UPDATE existing meal type and time ---
            if meal_id and meal_id != 'new':
                meal = get_object_or_404(CmsMasMealtype, mtypeid=meal_id)
                
                # 1. Update CmsMasMealtype
                meal.mtype = new_mtype
                meal.shortname = new_shortname
                meal.mrate = new_mrate_float
                meal.updatedby = user_name
                meal.updateddate = timezone.now()
                meal.save()
                
                # 2. Update CmsMasCantime (Assumes one entry per mtypeid)
                cantime_data = {
                    'starttime': new_starttime,
                    'endtime': new_endtime,
                    'updatedby': user_name,
                    'updateddate': timezone.now(),
                }
                
                # Use update_or_create to handle missing Cantime entry robustly
                CmsMasCantime.objects.update_or_create(
                    mtypeid=meal_id,
                    defaults={
                        **cantime_data, 
                        'createdby': user_name, 
                        'createddate': timezone.now(),
                        'isnextday': False 
                    }
                )
                
                return JsonResponse({'status': 'success', 'message': 'Meal and Time updated successfully.', 'mtypeid': meal.mtypeid}, status=200)

            # --- CREATE new meal type and time ---
            else:
                # FIX 2: Removed sortorder calculation
                
                # 1. Create CmsMasMealtype
                new_meal = CmsMasMealtype.objects.create(
                    mtype=new_mtype,
                    shortname=new_shortname,
                    mrate=new_mrate_float,
                    isbio=False,
                    isactive=True,
                    createdby=user_name,
                    createddate=timezone.now()
                )
                
                # 2. Create CmsMasCantime
                CmsMasCantime.objects.create(
                    mtypeid=new_meal.mtypeid,
                    starttime=new_starttime,
                    endtime=new_endtime,
                    isnextday=False,
                    createdby=user_name,
                    createddate=timezone.now()
                )
                
                return JsonResponse({
                    'status': 'success', 
                    'message': 'New meal created successfully.',
                    'mtypeid': new_meal.mtypeid
                }, status=201)

        return JsonResponse({'status': 'error', 'message': 'Invalid action or missing ID.'}, status=400)

    except json.JSONDecodeError:
        return JsonResponse({'status': 'error', 'message': 'Invalid JSON format'}, status=400)
    except CmsMasMealtype.DoesNotExist:
        return JsonResponse({'status': 'error', 'message': 'Meal not found.'}, status=404)
    except Exception as e:
        print(f"Server exception in meal_master_api: {e}")
        return JsonResponse({'status': 'error', 'message': f'Server exception: {str(e)}'}, status=500)
#Meal Master section ends here
                
        
#Meal menu section starts here
   
DAY_ORDER = {
    'Monday': 1, 'Tuesday': 2, 'Wednesday': 3, 'Thursday': 4, 
    'Friday': 5, 'Saturday': 6, 'Sunday': 7
}

@login_required_custom
def meal_menu(request):
    user_id = request.session.get("user_id")
    user = Users.objects.filter(userid=user_id).first()

    if not user:
        return redirect("login")

    # Fetch all menu entries
    menu_queryset = CmsMasMemenu.objects.all()
    menu_list = list(menu_queryset.values(
        'wmpid', 'day', 'breakfast', 'lunch', 'dinner'
    ))

    menu_list.sort(key=lambda x: DAY_ORDER.get(x['day'], 99))
    
    menu_json = json.dumps(menu_list, default=str)

    context = {
        'menu_items': menu_json,
        'user_id': user_id, # Pass user_id for 'updatedby' field
    }
    return render(request, "cms/meal_menu.html", context)

@csrf_exempt
@login_required_custom
def save_meal_menu(request):
    user_id = request.session.get("user_id")
    
    if request.method == 'POST':
       
        try: 
            data = json.loads(request.body)
            action = data.get('action')
            menu_item_data = data.get('menu_item', {}) 
            wmpid = menu_item_data.get('wmpid') 
            day = menu_item_data.get('day')
            breakfast = menu_item_data.get('breakfast')
            lunch = menu_item_data.get('lunch')
            dinner = menu_item_data.get('dinner')

            # --- Logic for ADDING a new row ---
            if action == 'add':
               
                if not day or len(day) > 10:
                     return JsonResponse({'status': 'error', 'message': 'Day name must be unique and between 1 and 10 characters.'}, status=400)

                try:
                    new_item = CmsMasMemenu.objects.create(
                        day=day, 
                        breakfast=breakfast,
                        lunch=lunch,
                        dinner=dinner,
                        createdby=user_id, # Assuming 'createdby' exists
                        createddate=now(),
                        updatedby=user_id,
                        updatedon=now()
                    )
                    return JsonResponse({
                        'status': 'success', 
                        'wmpid': new_item.wmpid, 
                        'message': f"Menu for {day} added successfully."
                    })
                except IntegrityError:
                    return JsonResponse({'status': 'error', 'message': f"Error: A menu entry for '{day}' already exists (must be unique)."}, status=400)
                except DataError:
                    return JsonResponse({'status': 'error', 'message': 'Error: Day name is too long (Max 10 characters).'}, status=400)

            # --- Logic for EDITING an existing row ---
            elif action == 'edit':
                if not wmpid or str(wmpid).startswith('temp-'):
                     return JsonResponse({'status': 'error', 'message': 'Invalid ID for edit operation.'}, status=400)
                
                menu_obj = CmsMasMemenu.objects.filter(wmpid=wmpid).first()
                
                if not menu_obj:
                    return JsonResponse({'status': 'error', 'message': f'Menu item with WMPID {wmpid} not found.'}, status=404)
                
                if menu_obj.day != day:
                    if CmsMasMemenu.objects.filter(day=day).exclude(wmpid=wmpid).exists():
                         return JsonResponse({'status': 'error', 'message': f"Error: The day '{day}' already exists."}, status=400)
                    menu_obj.day = day 
                menu_obj.breakfast = breakfast
                menu_obj.lunch = lunch
                menu_obj.dinner = dinner
                menu_obj.updatedby = user_id
                menu_obj.updatedon = now()
                menu_obj.save()
                return JsonResponse({
                    'status': 'success', 
                    'wmpid': menu_obj.wmpid,
                    'message': f"Menu for {menu_obj.day} updated successfully."
                })
            
            # --- Logic for DELETING a row ---
            elif action == 'delete':
                wmpid_to_delete = wmpid 

                if not wmpid_to_delete:
                    return JsonResponse({'status': 'error', 'message': 'Missing WMPID for delete.'}, status=400)
    
                try:
                    db_wmpid = int(wmpid_to_delete)
                except ValueError:
                    return JsonResponse({'status': 'error', 'message': 'Invalid ID format for deletion.'}, status=400)

                try:   
                    delete_count, _ = CmsMasMemenu.objects.filter(wmpid=db_wmpid).delete()
                    if delete_count == 0:
                        return JsonResponse({'status': 'error', 'message': f'Menu item with ID {db_wmpid} not found or already deleted.'}, status=404) 
                    return JsonResponse({
                        'status': 'success', 
                        'wmpid': str(db_wmpid), 
                        'message': 'Menu item deleted successfully.'
                    })

                except Exception as e:
                    return JsonResponse({'status': 'error', 'message': f'Database error during deletion: {str(e)}'}, status=500)
            
        # --- Exception Handlers ---
        except json.JSONDecodeError:
            return JsonResponse({'status': 'error', 'message': 'Invalid JSON format'}, status=400)
        except Exception as e:
            print(f"Server exception in save_meal_menu: {e}") 
            return JsonResponse({'status': 'error', 'message': f'Server exception: {str(e)}'}, status=500)
#Meal menu section ends here

#Guest category master section starts here
@login_required_custom
def guest_category_master(request):
    user_id = request.session.get("user_id")
    
    categories = list(CmsMasGuestcatg.objects.all().values())
    context = {
        'categories': json.dumps(categories, cls=DjangoJSONEncoder),
    }
    return render(request, 'cms/guest_category_master.html', context)

# In app/cms.py

@csrf_exempt
@login_required_custom
def save_guest_category(request):
    
    user_id = request.session.get("user_id")
    
    if request.method == 'POST':
        try: 
            data = json.loads(request.body)
            action = data.get('action')
            
            item_data = data.get('menu_item', {}) 
            
            guestcatgid = item_data.get('guestcatgid') 
            name = item_data.get('name')
            description = item_data.get('description')
            isactive = item_data.get('isactive', True) 

            
            # --- Common Validation ---
            if action in ['add', 'edit'] and not name:
                return JsonResponse({'status': 'error', 'message': 'Category Name is required.'}, status=400)

            # --- Logic for ADDING a new row ---
            if action == 'add':
                
                if CmsMasGuestcatg.objects.filter(name=name).exists():
                    return JsonResponse({'status': 'error', 'message': f"Error: Category name '{name}' already exists (must be unique)."}, status=400)
                
                new_item = CmsMasGuestcatg.objects.create(
                    name=name, 
                    description=description,
                    isactive=isactive,
                    createdby=user_id,
                    createddate=now(),
                    updatedby=user_id,
                    updatedon=now()
                )
                return JsonResponse({
                    'status': 'success', 
                    'guestcatgid': new_item.guestcatgid, 
                    'message': f"Category '{name}' added successfully."
                })

            # --- Logic for EDITING an existing row ---
            elif action == 'edit':
                
                if str(guestcatgid).startswith('temp-'):
                    return JsonResponse({'status': 'error', 'message': 'Invalid ID for edit operation.'}, status=400)
                
                try:
                    menu_obj = CmsMasGuestcatg.objects.get(guestcatgid=guestcatgid)
                except CmsMasGuestcatg.DoesNotExist:
                    return JsonResponse({'status': 'error', 'message': f'Category with ID {guestcatgid} not found.'}, status=404)
                
                
                if menu_obj.name != name:
                    if CmsMasGuestcatg.objects.filter(name=name).exclude(guestcatgid=guestcatgid).exists():
                        return JsonResponse({'status': 'error', 'message': f"Error: The category name '{name}' already exists."}, status=400)
                    menu_obj.name = name
                
                # Update the remaining fields
                menu_obj.description = description
                menu_obj.isactive = isactive
                menu_obj.updatedby = user_id
                menu_obj.updatedon = now()
                menu_obj.save()

                return JsonResponse({
                    'status': 'success', 
                    'guestcatgid': menu_obj.guestcatgid,
                    'message': f"Category '{menu_obj.name}' updated successfully."
                })
            
            # --- Logic for DELETING a row ---
            elif action == 'delete':
                id_to_delete = guestcatgid 

                if not id_to_delete or str(id_to_delete).startswith('temp-'):
                    return JsonResponse({'status': 'error', 'message': 'Invalid ID for delete.'}, status=400)
                
                try:
                    db_id = int(id_to_delete)
                    delete_count, _ = CmsMasGuestcatg.objects.filter(guestcatgid=db_id).delete()

                    if delete_count == 0:
                        return JsonResponse({'status': 'error', 'message': f'Category with ID {db_id} not found or already deleted.'}, status=404)
                    
                    return JsonResponse({
                        'status': 'success', 
                        'guestcatgid': str(db_id), 
                        'message': 'Category deleted successfully.'
                    })

                except ValueError:
                    return JsonResponse({'status': 'error', 'message': 'Invalid ID format for deletion.'}, status=400)
                except Exception as e:
                    return JsonResponse({'status': 'error', 'message': f'Database error during deletion: {str(e)}'}, status=500)
        
        # --- Exception Handlers ---
        except json.JSONDecodeError:
            return JsonResponse({'status': 'error', 'message': 'Invalid JSON format'}, status=400)
        except Exception as e:
            print(f"Server exception in save_guest_category: {e}") 
            return JsonResponse({'status': 'error', 'message': f'Server exception: {str(e)}'}, status=500)
    
    return JsonResponse({'status': 'error', 'message': 'Method not allowed or no action taken.'}, status=405)





def canteen_summary(request):
    return render(request, "cms/canteen_summary.html")

def canteen_report(request):
    return render(request, "cms/canteen_report.html")

def canteen_devices(request):
    return render(request, "cms/canteen_devices.html")

def canteen_inventory(request):
    return render(request, "cms/canteen_inventory.html")

def canteen_activities(request):
    return render(request,"cms/canteen_activities.html")

def manual_entry_employees(request):
    return render(request, "cms/manual_entry_employees.html")

def manual_entry_guests(request):
    return render(request, "cms/manual_entry_guests.html")


def canteen_assets(request):
    return render(request, "cms/canteen_assets.html")




