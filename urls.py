from django.urls import path
from . import views
from . import Attendance
from . import Approvals
from . import master
from . import admin
from . import agent
from . import Menu
from . import send_whatsapp_test
from . import cms
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("", views.home, name="home_page"),
    path("upload/", views.upload_media, name="upload_media"),
    path("base/",views.base,name="base"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path('signup/', views.signup, name='signup'),
    path('bulk-signup/', views.bulk_signup, name='bulk_signup'),
    path('manage-users/', views.manage_users, name='manage_users'),
    path('manage-users/action/', views.bulk_user_action, name='bulk_user_action'),
    path('user_profile/',views.user_profile,name="user_profile"),
    path('update-profile-photo/', views.update_profile_photo, name='update_profile_photo'),
    path('remove-profile-photo/', views.remove_profile_photo, name='remove_profile_photo'),
    path('update-full-name/', views.update_full_name, name='update_full_name'),
    path("reset-password/", views.reset_password, name="reset_password"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path('fetch_birthday_details/', views.fetch_birthday_details, name="birthday_details"),
    path('get_employee_details/', views.get_employee_details, name='get_employee_details'), 
    path('filter_employee_details/', views.filter_employee_details, name='filter_employee_details'),
    path("report/",views.report,name="report"),
    path("reports/", views.reports, name="reports"),
    path('summary/', views.summary, name='summary'),
    path("generate_summary/", views.generate_summary, name="generate_summary"),
    path("view_report/", views.serve_report, name="view_report"),
    path("download_pdf/", views.download_pdf, name="download_pdf"),
#_________________________________________________________________________________
#Admin
    path("Admin_area/", admin.Admin_area, name="Admin_area"),
    path("add_group/", admin.add_group, name="add_group"),
    path("delete_group/", admin.delete_group, name="delete_group"),
    path('assign_rights/<int:groupid>/', admin.assign_rights, name='assign_rights'),
#_________________________________________________________________________________
# masters 
    #Business
    path('Country/',master.Country,name='Country',),
    path('save_country/',master.save_country,name='save_country'),
    path("edit-country/",master.edit_country, name="edit_country"),
    path("delete-country/", master.delete_country, name="delete_country"),
    #Location
    path('Location/', master.Location,name='Location'),
    path("save-location/", master.save_location, name="save_location"),
    path("edit-location/", master.edit_location, name="edit_location"),
    path("updateseleted_location/", master.updateseleted_location, name="updateseleted_location"),
    path("delete_location/", master.delete_location, name="delete_location"),
    #Business
    path('Business/',master.Business,name='Business'),
    path("save-business/", master.save_business, name="save_business"),
    path("loc_autocomplete/", master.loc_autocomplete, name="loc_autocomplete"),
    path('edit-business/', master.edit_business, name='edit_business'),
    path("delete-business/", master.delete_business, name="delete_business"),
    #workdivision
    path('Workdivision/',master.Workdivision,name='Workdivision'),
    path("save_workdivision/", master.save_workdivision, name="save_workdivision"),
    path("edit_workdivision/", master.edit_workdivision, name="edit_workdivision"),
    path("delete_workdivision/", master.delete_workdivision, name="delete_workdivision"),
    #autoshift group
    path('autoshift_group/',master.autoshift_group,name='autoshift_group'),
    path("save_autoshift_group/", master.save_autoshift_group, name="save_autoshift_group"),
    path("edit_autoshift_group/", master.edit_autoshift_group, name="edit_autoshift_group"),
    path("delete_autoshift_group/", master.delete_autoshift_group, name="delete_autoshift_group"),
    path("get_autoshift_details/<int:group_id>/", master.get_autoshift_details, name="get_autoshift_details"),
    path("save_autoshift_detail/",master.save_autoshift_detail,name="save_autoshift_detail"),
    path("get_autoshift_detail_new/<int:id>/", master.get_autoshift_detail_new, name="get_autoshift_detail_new"),
    path("update_autoshift_detail/", master.update_autoshift_detail, name="update_autoshift_detail"),
    path("delete_autoshift/<int:pk>/", master.delete_autoshift, name="delete_autoshift"),
    path("get_shiftname/<str:shiftcode>/", master.get_shiftname, name="get_shiftname"),
    path("save_plantshift/", master.save_plantshift, name="save_plantshift"),
    path("save_shift/",master.save_shift,name="save_shift"),
    #PlantSetup
    path("subdepartment/",master.subdepartment,name="subdepartment"),
    path("designation/",master.designation,name="designation"),
    path("Unitsection/",master.Unitsection,name="Unitsection"),
    #Shift Relay Group
    path("shift_relay_group/",master.shift_relay_group,name="shift_relay_group"),
    path("save_shift_relay_group/",master.save_shift_relay_group,name="save_shift_relay_group"),
    path("edit_shift_relay_group/",master.edit_shift_relay_group,name="edit_shift_relay_group"),
    #mini modal shift relay details
    path("shiftrelay-details/<int:srgrpid>/", master.get_shiftrelay_details, name="get_shiftrelay_details"),
    path("save_shiftrelay_detail/",master.save_shiftrelay_detail,name="save_shiftrelay_detail"),
    path("view_shiftrelay_detail/<int:id>/",master.view_shiftrelay_detail,name="view_shiftrelay_detail"),
    path("edit_shiftrelay_detail/",master.edit_shiftrelay_detail,name="edit_shiftrelay_detail"),
    path('delete_shift/<int:pk>/', master.delete_shift, name='delete_shift'),
    #Plant-Section
    path("plant_section/",master.plant_section,name="plant_section"),
    path("save_PlantSection/",master.save_PlantSection,name="save_PlantSection"),
    path("save_section_mini_modal/",master.save_section_mini_modal,name="save_section_mini_modal"),
    path("edit_plantsection/",master.edit_plantsection,name="edit_plantsection"),
    #bank
    path('bank/', master.bank_view, name='bank'),
    path('bankmodal/', master.bank_modal, name='bank_modal'),  
    path('add-branch/', master.add_bank_branch, name='add_bank_branch'),
    path('edit-branch/', master.edit_bank_branch, name='edit_bank_branch'),
    path('ajax/get-banknames/', master.get_banknames_by_codes, name='get_banknames_by_codes'),
    path('save_bank/', master.save_bank, name='save_bank'),
    path('delete-banks/', master.delete_banks, name='delete_banks'),
    path('banks/update/', master.update_bank, name='update_bank'), 
    path('delete-bank-branch/', master.delete_bank_branch, name='delete_bank_branch'),
    path('currency/', master.currency, name='currency'),
    path('currency/update/', master.update_currency, name='update_currency'),
    path('currency/save/', master.save_currency, name='save_currency'),
    path('currency/delete/', master.delete_currency, name='delete_currency'),
    path('currency_history/', master.currency_history, name='currency_history'),
    path('currency_history/update/', master.update_currency_history, name='update_currency_history'),
    path('currency_history/save/', master.save_currency_history, name='save_currency_history'),
    path('currency_history/delete/', master.delete_currency_history, name='delete_currency_history'),
    path('deduction_heads/', master.deduction_heads, name='deduction_heads'),
    path('deduction_heads/update/', master.update_deduction_head, name='update_deduction_head'),
    path('deduction_heads/save/', master.save_deduction_head, name='save_deduction_head'),
    path('deduction_heads/delete/', master.delete_deduction_head, name='delete_deduction_head'),
    path('earn-heads/', master.earn_heads, name='earn_heads'),
    path('earn-heads/update/', master.update_earnheads, name='earnheads_update'),
    path('earn-heads/save/', master.save_earnhead, name='earnheads_save'),
    path('earn-heads/delete/', master.delete_earnhead, name='earnheads_delete'),
    # Fiscal Year URLs
    path('fiscal-year/', master.fiscal_year, name='fiscal_year'),
    path('fiscal-year/update/', master.update_fiscal_year, name='fiscal_year_update'),
    path('fiscal-year/save/', master.save_fiscal_year, name='fiscal_year_save'),
    path('fiscal-year/delete/', master.delete_fiscal_year, name='fiscal_year_delete'),
    # Salary Template URLs
    path('salary-template/', master.salary_template, name='salary_template'),
    path('salary-template/update/', master.update_salary_template, name='salary_template_update'),
    path('salary-template/save/', master.save_salary_template, name='salary_template_save'),
    path('salary-template/delete/', master.delete_salary_template, name='salary_template_delete'),
    path('salary-modal/', master.salary_modal, name='salary_modal'),
    path('get-salary-codes/', master.get_salary_codes, name='get_salary_codes'),
    path('add-salary-template/', master.add_salary_template, name='add_salary_template'),
    path('get-salary-template-details/', master.get_salary_template_details, name='get_salary_template_details'),
    path('edit-salary-template/', master.edit_salary_template, name='edit_salary_template'),
    path('delete-salary-template/', master.delete_salary_template, name='delete_salary_template'),
    #General
    path('agerange/', master.agerange, name='agerange'),
    path('agerange/save/', master.save_agerange, name='save_agerange'),
    path('agerange/update/', master.update_agerange, name='update_agerange'),
    path('agerange/delete/', master.delete_agerange, name='delete_agerange'),
    path('bloodgroup/', master.bloodgroup, name='bloodgroup'),
    path('bloodgroup/save/', master.save_bloodgroup, name='save_bloodgroup'),
    path('bloodgroup/update/', master.update_bloodgroup, name='update_bloodgroup'),
    path('bloodgroup/delete/', master.delete_bloodgroup, name='delete_bloodgroup'),
    path('checklist/', master.checklist, name='checklist'),
    path('checklist/save/', master.save_checklist, name='save_checklist'),
    path('checklist/update/', master.update_checklist, name='update_checklist'),
    path('checklist/delete/', master.delete_checklist, name='delete_checklist'),
    path('documents/', master.documents, name='documents'),
    path('documents/save/', master.save_document, name='save_document'),
    path('documents/update/', master.update_document, name='update_document'),
    path('documents/delete/', master.delete_document, name='delete_document'),
    path('educlevel/', master.educlevel, name='educlevel'),
    path('save_educlevel/', master.save_educlevel, name='save_educlevel'),
    path('update_educlevel/', master.update_educlevel, name='update_educlevel'),
    path('delete_educlevel/', master.delete_educlevel, name='delete_educlevel'),
    path('loan/', master.loan, name='loan'),
    path('save_loan/', master.save_loan, name='save_loan'),
    path('update_loan/', master.update_loan, name='update_loan'),
    path('delete_loan/', master.delete_loan, name='delete_loan'),
    path('marital-status/', master.marital_status, name='maritalstatus'),
    path('marital-status/save/', master.save_marital_status, name='save_maritalstatus'),
    path('marital-status/update/', master.update_marital_status, name='update_maritalstatus'),
    path('marital-status/delete/', master.delete_marital_status, name='delete_maritalstatus'),
    path('language/', master.language, name='language'),
    path('language/save/', master.save_language, name='save_language'),
    path('language/update/', master.update_language, name='update_language'),
    path('language/delete/', master.delete_language, name='delete_language'),
    path('paymode/',master.paymode, name='paymode'),
    path('save_paymode/', master.save_paymode, name='save_paymode'),
    path('update_paymode/', master.update_paymode, name='update_paymode'),
    path('delete_paymode/', master.delete_paymode, name='delete_paymode'),
    path('proftax/', master.proftax, name='proftax'),
    path('save_proftax/', master.save_proftax, name='save_proftax'),
    path('update_proftax/', master.update_proftax, name='update_proftax'),
    path('delete_proftax/', master.delete_proftax, name='delete_proftax'),
    path('salrange/',master.salrange, name='salrange'),
    path('salrange/save/', master.save_salrange, name='save_salrange'),
    path('salrange/update/', master.update_salrange, name='update_salrange'),
    path('salrange/delete/', master.delete_salrange, name='delete_salrange'),
    path('salranged/',master.salranged, name='salranged'),
    path('salranged/save/', master.save_salranged, name='save_salranged'),
    path('salranged/update/', master.update_salranged, name='update_salranged'),
    path('salranged/delete/', master.delete_salranged, name='delete_salranged'),
    path('serranged/',master.serranged, name='serranged'),
    path('serranged/save/', master.save_serranged, name='save_serranged'),
    path('serranged/update/', master.update_serranged, name='update_serranged'),
    path('serranged/delete/', master.delete_serranged, name='delete_serranged'),
    path('leaverange/', master.leaverange, name='leaverange'),
    path('leaverange/save/', master.save_leaverange, name='save_leaverange'),
    path('leaverange/update/', master.update_leaverange, name='update_leaverange'),
    path('leaverange/delete/', master.delete_leaverange, name='delete_leaverange'),
    path('vehicle-type/', master.vehicle_type, name='vehicle_type'),
    path('save-vehicle-type/', master.save_vehicle_type, name='save_vehicle_type'),
    path('update-vehicle-type/', master.update_vehicle_type, name='update_vehicle_type'),
    path('delete-vehicle-type/', master.delete_vehicle_type, name='delete_vehicle_type'),
    path('vehicle-route/', master.vehicle_route, name='vehicle_route'),
    path('save-vehroute/', master.save_vehroute, name='save_vehroute'),
    path('update-vehroute/', master.update_vehroute, name='update_vehroute'),
    path('delete-vehroute/', master.delete_vehroute, name='delete_vehroute'),
    path('area/', master.area, name='area'),
    path('save_area/', master.save_area, name='save_area'),
    path('update_area/', master.update_area, name='update_area'),
    path('delete_area/', master.delete_area, name='delete_area'),
    path('actshift/', master.actshift_list, name='actshift_list'),
    path('actshift/save/', master.save_actshift, name='save_actshift'),
    path('actshift/update/', master.update_actshift, name='update_actshift'),
    path('actshift/delete/', master.delete_actshift, name='delete_actshift'),
    path('capacity/', master.plant_capacity, name='plant_capacity'),
    path('plant_capacity/save/', master.save_plant_capacity, name='save_plant_capacity'),
    path('plant_capacity/update/', master.update_plant_capacity, name='update_plant_capacity'),
    path('plant_capacity/delete/', master.delete_plant_capacity, name='delete_plant_capacity'),
    path('get-capacity-details/', master.get_capacity_details, name='get_capacity_details'),
    path('get-shift-codes/', master.get_shift_codes, name='get_shift_codes'),
    path("add-department/", master.add_department, name="add_department"),
    path("add-subdepartment/", master.add_subdepartment, name="add_subdepartment"),
    path("add-designation/", master.add_designation, name="add_designation"),
    path('plant-capacity-modal/', master.plant_capacity_modal, name='plant_capacity_modal'),
    path('add-plant-capacity-shift/', master.add_plant_capacity_shift, name='add_plant_capacity_shift'),
    path('edit-plant-capacity-shift/', master.edit_plant_capacity_shift, name='edit_plant_capacity_shift'),
    path('delete-plant-capacity-shift/', master.delete_plant_capacity_shift, name='delete_plant_capacity_shift'),

    path("get-min-salaries/", master.get_min_salaries, name="get_min_salaries"),
    path("update-min-salaries/", master.update_min_salaries, name="update_min_salaries"),

    path('plant-management/', master.plant_management, name='plant_management'),
    path('save-plant/', master.save_plant, name='save_plant'),
    path('update-plant/', master.update_plant, name='update_plant'),
    path('delete-plant/', master.delete_plant, name='delete_plant'),
    path('plant-capacity-modal/', master.plant_capacity_modal, name='plant_capacity_modal'),
    path('plant-management-details/', master.plant_management_details, name='plant_management_details'),
    path('save-license/', master.save_license, name='save_license'),
    path('dispensary/', master.dispensary, name='dispensary'),
    path('dispensary/save/', master.save_dispensary, name='save_dispensary'),
    path('dispensary/update/', master.update_dispensary, name='update_dispensary'),
    path('dispensary/delete/', master.delete_dispensary, name='delete_dispensary'),
    # path('plant-management/', views.plant_management, name='plant_management'),
    path('plant-contact-data/', master.plant_contact_data, name='plant_contact_data'),
    path('plant-bank-data/', master.plant_bank_data, name='plant_bank_data'),
    path('plant-leave-data/', master.plant_leave_data, name='plant_leave_data'),
    path('add-plant-contact/', master.add_plant_contact, name='add_plant_contact'),
    path('edit-plant-contact/', master.edit_plant_contact, name='edit_plant_contact'),
    path('delete-plant-contact/', master.delete_plant_contact, name='delete_plant_contact'),
    path('add-plant-bank/', master.add_plant_bank, name='add_plant_bank'),
    path('edit-plant-bank/', master.edit_plant_bank, name='edit_plant_bank'),
    path('delete-plant-bank/', master.delete_plant_bank, name='delete_plant_bank'),
    path('add-plant-leave/', master.add_plant_leave, name='add_plant_leave'),
    path('edit-plant-leave/', master.edit_plant_leave, name='edit_plant_leave'),
    path('delete-plant-leave/', master.delete_plant_leave, name='delete_plant_leave'),
    # Plant management URLs
    path('plant-shift-data/', master.plant_shift_data, name='plant_shift_data'),
    path('plant-parameters-data/', master.plant_parameters_data, name='plant_parameters_data'),
    path('add-plant-shift/', master.add_plant_shift, name='add_plant_shift'),
    path('edit-plant-shift/', master.edit_plant_shift, name='edit_plant_shift'),
    path('delete-plant-shift/', master.delete_plant_shift, name='delete_plant_shift'),
    path('update-plant-parameters/', master.update_plant_parameters, name='update_plant_parameters'),
    path('get-plant-contact/', master.get_plant_contact, name='get_plant_contact'),
    path('get-plant-bank/', master.get_plant_bank, name='get_plant_bank'),
    path('get-plant-leave/', master.get_plant_leave, name='get_plant_leave'),
    path('get-plant-shift/', master.get_plant_shift, name='get_plant_shift'),
    path('bank_branch_list/',master.bank_branch_list,name="bank_branch_list"),
    # Dropdown Options Management
    path('add-department/', master.add_department, name='add_department'),
    path('add-subdepartment/', master.add_subdepartment, name='add_subdepartment'),
    path('add-designation/', master.add_designation, name='add_designation'),
    path('add-business/', master.add_business, name='add_business'),
    #Holiday
    path('Holidays/',master.Holidays,name="Holidays"),
    path("save_holiday/", master.save_holiday, name="save_holiday"),
    path("edit_holiday/", master.edit_holiday, name="edit_holiday"),
    path("delete_holiday/", master.delete_holiday, name="delete_holiday"),
    #category
    path("category/",master.category,name="category"),
    path("save_category/",master.save_category,name="save_category"),
    path("edit_category/",master.edit_category,name="edit_category"),
    path("delete_category/",master.delete_category,name="delete_category"),
    #skill level
    path("skill_level/",master.skill_level,name="skill_level"),
    path("save_skill_level/",master.save_skill_level,name="save_skill_level"),
    path("edit_skill_level/",master.edit_skill_level,name="edit_skill_level"),
    path("delete_skill_level/",master.delete_skill_level,name="delete_skill_level"),
    #grade
    path('grade/',master.Grade,name="grade"),
    path('save_grade/',master.save_grade,name="save_grade"),
    path('edit_grade/',master.edit_grade,name="edit_grade"),
    path('delete_grade/',master.delete_grade,name="delete_grade"),
    #OT pattern
    path('OTpattern/',master.OTpattern,name="OTpattern"),
    path('save_otpattern/', master.save_otpattern, name='save_otpattern'),
    path('edit_otpattern/', master.edit_otpattern, name='edit_otpattern'),
    path('delete_otpattern/', master.delete_otpattern, name='delete_otpattern'),
    #Trainings
    path('Trainings/',master.Trainings,name="Trainings"),
    path('save_trainings/',master.save_trainings,name="save_trainings"),
    path('edit_trainings/',master.edit_trainings,name="edit_trainings"),
    path('delete_trainings/',master.delete_trainings,name="delete_trainings"),
    #Section
    path('Section/',master.Section,name="Section"),
    path('save_section/',master.save_section,name="save_section"),
    path('edit_section/',master.edit_section,name="edit_section"),
    path('delete_sections/',master.delete_sections,name="delete_sections"),
    #Salary Month
    path('salary_month/',master.SalaryMonth,name="salary_month"),
    path('save_salary_month/',master.save_salary_month,name="save_salary_month"),
    path('edit_salary_month/', master.edit_salary_month, name='edit_salary_month'),
    path('delete_salary_month/', master.delete_salary_month, name='delete_salary_month'),
    #F11Group
    path('F11Group/',master.F11Group,name="F11Group"),
    path('save_F11Group/',master.save_F11Group,name="save_F11Group"),
    path('edit_F11Group/',master.edit_F11Group,name="edit_F11Group"),
    path('delete_F11Group/',master.delete_F11Group,name="delete_F11Group"),
    #Exit Reason Actual
    path('Exit_reason_actual/',master.Exit_reason_actual,name="Exit_reason_actual"),
    path('save_Exit_reason_actual/',master.save_Exit_reason_actual,name="save_Exit_reason_actual"),
    path('edit_Exit_reason_actual/',master.edit_Exit_reason_actual,name="edit_Exit_reason_actual"),
    path('delete_Exit_reason_actual',master.delete_Exit_reason_actual,name='delete_Exit_reason_actual'),
    #Exit Reason Statutory
    path('Exit_reason_statutory/',master.Exit_reason_statutory,name='Exit_reason_statutory'),
    path('save_Exit_reason_statutory/',master.save_Exit_reason_statutory,name="save_Exit_reason_statutory"),
    path('edit_Exit_reason_statutory/',master.edit_Exit_reason_statutory,name="edit_Exit_reason_statutory"),
    path('delete_Exit_reason_statutory/',master.delete_Exit_reason_statutory,name="delete_Exit_reason_statutory"),
    #Subcategory
    path('subcategory/',master.subcategory,name="subcategory"),
    path('save_subcategory/',master.save_subcategory,name="save_subcategory"),
    #Bonus Setting
    path('bonus_setting/',master.bonus_setting,name="bonus_setting"),
    path('save_bonus_setting/',master.save_bonus_setting,name="save_bonus_setting"),
    path('edit_bonus_setting/',master.edit_bonus_setting,name="edit_bonus_setting"),
    path('delete_bonus_setting/',master.delete_bonus_setting,name="delete_bonus_setting"),
    #Reasonforshift_correction
    path('Reasonforshift_correction/',master.Reasonforshift_correction,name="Reasonforshift_correction"),
    path('save_shift_correction_reason/',master.save_shift_correction_reason,name="save_shift_correction_reason"),
    path('edit_shift_correction_reason/',master.edit_shift_correction_reason,name="edit_shift_correction_reason"),
    path('delete_shift_correction_reason/',master.delete_shift_correction_reason,name="delete_shift_correction_reason"),
    #Attn Incentive
    path('Attn_Incentive/',master.Attn_Incentive,name='Attn_Incentive'),
    path('save_Attn_Incentive/',master.save_Attn_Incentive,name="save_Attn_Incentive"),
    path('edit_Attn_Incentive/',master.edit_attn_incentive,name="edit_Attn_Incentive"),
    path('delete_attn_incentive/',master.delete_attn_incentive,name="delete_attn_incentive"),
    #Attn Inc Description
    path('get_attninc_details/<int:mas_id>/', master.get_attninc_details, name='get_attninc_details'),
    path('save_attn_inc_detail/',master.save_attn_inc_detail,name="save_attn_inc_detail"),
    path('delete_attn_inc/<int:id>/', master.delete_attn_inc, name='delete_attn_inc'),
    path("get_attn_inc_detail/<int:id>/", master.get_attn_inc_detail, name="get_attn_inc_detail"),
    path("edit_attn_inc_detail/",master.edit_attn_inc_detail,name="edit_attn_inc_detail"),
    #Salary Week
    path('salary_week/',master.SalaryWeek,name="salary_week"),
    path('save_salary_week/',master.save_salary_week,name="save_salary_week"),
    path('edit_salary_week/',master.edit_salary_week,name="edit_salary_week"),
    path('delete_salary_week/',master.delete_salary_week,name="delete_salary_week"),
    #Hostel
    path('hostel/',master.hostel,name="hostel"),
    path('hostel_save/',master.hostel_save,name="hostel_save"),
    path('edit_hostel/',master.edit_hostel,name="edit_hostel"),
    path("delete_hostels/", master.delete_hostels, name="delete_hostels"),
    # building table view
    path("get-buildings/<int:hostel_id>/", master.get_buildings_by_hostel, name="get_buildings_by_hostel"),
    path("get_building_detail/<int:id>/", master.get_building_detail, name="get_building_detail"),
    path("add-building/", master.add_building, name="add_building"),
    path('edit_building/',master.edit_building,name="edit_building"),
    path('delete_building/<int:building_id>/', master.delete_building, name="delete_building"),
    #Floor
    path("get_floors_by_building/<int:building_id>/",master.get_floors_by_building,name="get_floors_by_building"),
    path("add_floor/",master.add_floor,name="add_floor"),
    #fetch data for edit modal floor
    path("get_floor/<int:floor_id>/", master.get_floor, name="get_floor"),
    path("update_floor/<int:floor_id>/", master.update_floor, name="update_floor"),
    path("floor/delete/<int:floor_id>/", master.delete_floor, name="delete_floor"),
    #Rooms
    path("get_rooms/<int:floor_id>/", master.get_rooms, name="get_rooms"),
    path("add_room/",master.add_room,name="add_room"),
    path('get_edit_room/<int:room_id>/', master.get_edit_room, name='get_edit_room'),
    # --- Save edited room via AJAX ---
    path('edit_room/', master.edit_room, name='edit_room'),
    path("delete_room/<int:room_id>/", master.delete_room, name="delete_room"),
    #Cot
    path("get_cots/<int:room_id>/", master.get_cots, name="get_cots"),
    path("add_cot/",master.add_cot,name="add_cot"),
    #fetch data for Cot
    path('get_cot_data/<int:cot_id>/', master.get_cot_data, name='get_cot_data'),
    path('edit_cot/<int:cot_id>/', master.edit_cot, name='edit_cot'),
    path('delete_cot/<int:cot_id>/', master.delete_cot, name='delete_cot'),
    #Room type
    path('roomtype/',master.RoomType,name="roomtype"),
    path("save_roomtype/", master.save_roomtype, name="save_roomtype"),
    path("edit_roomtype/", master.edit_roomtype, name="edit_roomtype"),
    path("delete_roomtype/", master.delete_roomtype, name="delete_roomtype"),
    #Exit Reason
    path('hostelexitreason/',master.hostelexitreason,name="hostelexitreason"),
    path('save_hostelexitreason/',master.save_hostelexitreason,name="save_hostelexitreason"),
    path('edit_exitreason/',master.edit_exitreason,name="edit_exitreason"),
    path('delete_exitreason/',master.delete_exitreason,name="delete_exitreason"),
    #_________________________________________________________________________________
#Registration____________________________________________________________________________
    path('employee-suggestions/', views.employee_suggestions, name='employee_suggestions'),
    path("usermanagement/",views.usermanagement,name="usermanagement"),
    path("column-presets/", views.column_preset_view, name="column_preset_view"),
    path('employee/<int:id>/', views.employee_detail, name='employee_detail'),
    # forms    
    path('api/dropdowns/', views.get_dropdown_data, name='get_dropdown_data'),
    path('api/positions/', views.get_positions, name='get_position_data'),
    path("api/generate-empno/", views.generate_empno, name="generate_empno"),
    path('add_new_employee/',views.add_new_employee,name='add_new_employee'),
    path('employee/edit/<int:empid>/', views.edit_employee, name='edit_employee'),
    # copy
    path("employee/copy/<int:emp_id>/", views.copy_employee_view, name="copy_employee"),
    # duplicate
    path("api/recent-employees/", views.recent_employees, name="recent_employees"),
    path("employee/duplicate/<int:id>/", views.duplicate_employee, name="duplicate_employee"),
    #personal 
    path('add-personal-info/', views.add_personal_info, name='add_personal_info'),
    path('employee/<int:id>/update_personal/', views.update_personal_details, name='update_personal_details'),
    # bank
    path('add_bankdetails/', views.add_bankdetails, name='add_bankdetails'),
    path('edit-bank-details/', views.edit_bankdetails, name='edit_bank_details'),
    path('ajax/bank-branch-handler/', views.bank_branch_handler, name='bank_branch_handler'),
    # statutary settings
    path('add-statutory-settings/', views.add_statutory_settings, name='add_statutory_settings'),
    path('statutory/edit/', views.edit_statutory_settings, name='edit_statutory_settings'),
    # education
    path("add-education/", views.add_education_details, name="add_education"),
    path("api/get-education-entry/<int:entry_id>/", views.get_education_entry, name="get_education_entry"),
    path("edit-education/", views.edit_education_details, name="edit_education"),
    # experience
    path("add-experience/", views.add_experience_details, name="add_experience"),
    path('api/get-experience-entry/<int:id>/', views.get_experience_entry, name='get_experience_entry'),
    path('edit-experience/', views.edit_experience, name='edit_experience'),
    # address
    path("add-address/", views.add_address, name="add_address"),
    path('api/locations/', views.get_locations, name='get_locations'),
    path('api/get-address/<int:id>/', views.get_address_entry, name='get_address_entry'),
    path('update-address/<int:id>/', views.update_address, name='update_address'),
    # family detsils
    path('employee/<int:empid>/add-family/', views.add_family_details, name='add_family_details'),
    path('api/get-family-detail/<int:family_id>/', views.get_family_detail, name='get_family_detail'),
    path('edit-family-detail/<int:id>/<int:empid>/', views.edit_family_detail, name='edit_family_detail'),
    # Documents
    path('add-document/<int:empid>/', views.add_document, name='add_document'),
    path('edit-document/<int:empid>/', views.edit_document, name='edit_document'),
    
    path('export_employees_excel/', views.export_employees_excel, name='export_employees_excel'),
    path('export_employees/', views.export_employees, name='export_employees'),
    path('check', views.check, name='check'),
    path('check-aadhaar/', views.check_aadhaar, name='check_aadhaar'),
    # salary
    path("salary/",views.salary, name="salary"),
    path('employee/shift/edit/<int:empno>/', views.edit_shift, name='edit_shift'),
    path('employee/update_wage/<int:salary_id>/',views.update_wage, name='update_wage'),
    path('employee/shift/lock_salaries/<int:empno>/', views.lock_salaries, name='lock_salaries'),
    path('employee/shift/check_lock_state/<int:empno>/', views.check_lock_state, name='check_lock_state'),
    path("monthlysalary/",views.Monthlysalary,name='monthlysalary'),
    path('employee/monthly/edit/<int:empno>/', views.edit_monthlyemployee, name='edit_monthlyemployee'),
    path('employee/update_monthly/<int:salary_id>/', views.update_monthly, name='update_mothlysalary'),
    path('employee/monthly/lock_salaries/<int:empno>/', views.lock_monthly_salaries, name='lock_salaries'),
    path('employee/monthly/check_lock_state/<int:empno>/', views.check_monthly_lock_state, name='check_lock_state'),
    path('export_monthsalary/', views.export_monthsalary, name='export_monthsalary'),
    path('export_monthsalary_excel/',views.export_monthsalary_excel, name='export_monthsalary_excel'),
    path('api/save-column-view/', views.save_column_view, name='save_column_view'),            
    path('api/get-column-views/', views.get_column_views, name='get_column_views'),
    path('api/delete-column-view/', views.delete_column_view, name='delete_column_view'),

#Activities___________________________________________________________________________    
    # employee agent allocation
    # leave application
    path('leaveapplication/',views.leaveapplication, name='leaveapplication'),
    path('api/get-employee-name/', views.get_employee_name, name='get_employee_name'),
    path('api/get-leave-data/',views.get_employee_leave_data, name='get_leave_data'),
    path('api/get-attn-leave-details/', views.get_attn_leave_details, name='get_attn_leave_details'),
    path('ajax/search-employee/', views.search_employee, name='search_employee'),
    path('api/get-leave-types/', views.get_leave_types, name='get_leave_types'),
    path('api/submit-leave-application/', views.submit_leave_application, name='submit_leave_application'),
    path('editleaveapplication/<int:empno>/', views.editleave, name='editleave_application'),
    path('leave/update/<int:empno>/', views.update_leave_application, name='update_leave_application'),
    path('ajax/emp-leave-grid/', views.emp_leave_grid, name='emp_leave_grid_ajax'),
    # loan application
    path('loanapplication/',views.loanapplication,name='loanapplications'),
    path('api/get-loan-details/', views.get_loan_details, name='get_loan_details'),
    path('api/get-loan-data/',views.get_employee_loan_data, name='get_loan_data'),
    path('api/get-pending-loans/', views.get_pending_loans, name='get_pending_loans'),
    path('addloanapplication/', views.addloanapplication, name='addloanapplication'),
    path('editloanapplication/<str:empno>/', views.editloanapplication, name='editloanapplication'),
    # loan payament master
    path('loan_payment_master/',views.Loan_Register,name='loan_register'),
    path('LoanRegister_suggestions/', views.LoanRegister_suggestions, name='LoanRegister_suggestions'),
    # transfer entry
    path('transfer-entry',views.transferentry,name="transfer-entry"),
    path('create-transfer-entry/', views.create_transfer_entry, name='create_transfer_entry'),
    path('transfers/edit/', views.edit_transfer_entry, name='edit_transfer_entry'),
    path('delete-transfer-entries/', views.delete_transfer_entries, name='delete_transfer_entries'),
    path("transfer/submit/", views.submit_transfer_entries, name="submit_transfer_entries"),
    path('get-employees/', views.get_employees, name='get_employees'),
    # deduction import
    path('deduction_import/', views.deduction_import, name='deduction_import'),
    # deduction verification
    path('deduction_verification/',views.deduction_verfication,name='deduction_verfication'),
    # deductions
    path('deductions/',views.deductions,name='deductions'),
    path('addnew_deduction/',views.addnew_deduction,name='addnew_deduction'),
    path('edit_deduction/',views.edit_deduction,name='edit_deduction'),
    path('deductions/import/process/', views.deductions_import_process, name='deductions_import_process'),
    # deduction import (A)
    path('deductions_a_check/', views.deductions_a_check, name='deductions_a_check'),
    path('deductions_a/', views.deductions_a, name='deductions_a'),
    # El generate
    path('el_generate/',views.el_generate,name='el_generate'),
    path('elgen-log/<int:id>/', views.get_elgen_log, name='get_elgen_log'),
    path('elgen-log/update/<int:id>/', views.update_elgen_log, name='update_elgen_log'),
    path('salary_generate_week/', views.salary_generate_week, name='salary_generate_week'), 
    path('salary_wadd_new/', views.salary_wadd_new, name='salary_wadd_new'),
    path('salary_generate_monthly',views.salary_generate_monthly, name='salary_generate_monthly'),
    path('loan_auto_reschedule/', views.loan_auto_reschedule, name='loan_auto_reschedule'),
    # increament
    path('ent_increment', views.ent_increment, name='ent_increment'),
    path('add_increment/', views.add_increment, name='add_increment'),
    path('update-status/', views.update_status, name='update_status'),
    path("get_salary_heads", views.get_salary_heads, name="get_salary_heads"),
    path('get-employee-salary/', views.get_employee_salary, name='get_employee_salary'),
    path("import-increments/", views.increment_import_process, name="import_increments"),
    # bonus generate
    path('Bonus_single/', views.Bonus_single, name='Bonus_single'),
    path('generate-bonus-from-filter/', views.generate_bonus_from_filter, name='generate_bonus_from_filter'),
    path('Bonusgen_SingleEmp/', views.Bonusgen_SingleEmp, name='Bonusgen_SingleEmp'),
    # bonus bulk
    path('bonus_generate/',views.bonus_generate,name='bonus_generate'),
    path("bonus_gen/<int:id>/", views.bonus_gen_view, name="bonus_gen_view"),
    path("delete_bonus_entries/", views.delete_bonus_entries, name="delete_bonus_entries"),
    path('generate-bonus/<int:log_id>/', views.generate_bonus, name='generate_bonus'),
    path('left-depletion-entry/', views.left_depletion_entry, name='Left_depletion_entry'),
    # permission
    path('permission/',views.permission,name='permission'),
    path('search-employees/', views.search_employees, name='search_employees'),
    path('api/permissions/', views.add_new_permission, name='add_new_permission'),
    path('api/get-permission-data/<int:permission_id>/', views.get_permission_data, name='get_permission_data'),
    path('api/update-permission/', views.update_permission, name='update_permission'),
    # plant transfer
    path('plant_transfer/',views.plant_transfer,name='plant_transfer'),
    path('ajax/plant_transfer_suggestions/', views.plant_transfer_suggestions, name='plant_transfer_suggestions'),
    path("ajax/unified-handler/", views.unified_ajax_handler, name="unified_ajax"),
    path('ajax/submit-plant-transfer/', views.submit_plant_transfer, name='submit_plant_transfer'),
    path('ajax/get-transfer-entry/', views.get_transfer_entry, name='get_transfer_entry'),
    path('ajax/update-plant-transfer/', views.update_plant_transfer, name='update_plant_transfer'),
    # ent settlement
    path('Ent_settlement/',views.Ent_settlement,name='Ent_settlement'),
    path('EntSettlement_suggestions/',views.EntSettlement_suggestions,name='EntSettlement_suggestions'),
    path('settlement/get/<int:pk>/', views.get_settlement, name='get_settlement'),
    path('settlement/revaluate/<int:pk>/', views.revaluate_settlement, name='revaluate_settlement'),
    path('settlement/update/<int:pk>/', views.update_settlement, name='update_settlement'),
    # hostel registration
    path('hostelregistration/', views.hostel_registration, name='hostelregistration'),
    path('hostel-registration/', views.newhostelregistration, name='hostel_registration'),
    path('hostel/get_employees/', views.get_employees, name='get_employees'),
    path('hostel/get-buildings/', views.get_buildings, name='get_buildings'),
    path('hostel/get-available-cots/', views.get_available_cots, name='get_available_cots'),
    path('hostel/save-registration/', views.save_hostel_registration, name='save_hostel_registration'),
    path('get-hostel-data/', views.get_hostel_data, name='get_hostel_data'),
    path('update-hostel-data/', views.update_hostel_data, name='update_hostel_data'),
    # transport allocation
    path('transport_allocation/',views.transport_allocation,name='transport_allocation'),    
    path("transportAllocation_suggestions", views.transportAllocation_suggestions, name="transportAllocation_suggestions"),
    path("transport/edit/<int:transport_id>/", views.edit_transport, name="edit_transport"),
    path('transport/get/<int:id>/', views.get_transport_entry, name='get_transport_entry'),
    path("bulk-update/", views.bulk_transport_update, name="bulk_transport_update"),
#_________________________________________________________________________________
# Reports
    path('emp_list_rpt/',views.emplistrpt,name='emp_list_rpt'),
    path('emp_range/',views.emp_range_analysis,name='emp_range'),
    path('report/<str:report_name>/', views.generate_report, name='generate_report'),
    path('api/report_dropdown/', views.get_report_dropdown, name='report_dropdown'),
#_________________________________________________________________________________
# Attendance
    # Today
    path('Today_summary/', Attendance.Today_summary,name='Today_summary'),
    path('attendance-details/', Attendance.attendance_details, name='attendance_details'),  
    path('run-tempattn/', Attendance.run_tempattn_sp, name='run_tempattn'),     
    path('hostel_strength/', Attendance.hostel_strength,name='hostel_strength'),
    path('employee-details/<str:level>/<int:level_id>/<str:status>/', Attendance.hostelemployee_details, name='employee_details'),
    path('Agent_strenthreport/',Attendance.Agent_strenthreport,name='Agent_strenthreport'),
    path('Agent_dashboard/',Attendance.Agent_dashboard,name='Agent_dashboard'),
    path('Transport_strengthreport/',Attendance.Transport_strengthreport,name='Transport_strengthreport'),
    path('Transport_dashboard/',Attendance.Transport_dashboard,name='Transport_dashboard'),
    # Timecard
    path('Attendance/', Attendance.Attendance, name='Attendance'),
    path('Attendance_A/', Attendance.Attendance_A, name='Attendance_A'),
    path("attendance/hostel/", Attendance.Hostelwise_chart, name="Hostelwise_chart"),
    path('Attnactdaily/details/', Attendance.Attnactdaily_Details, name='Attnactdaily_Details'),
    path('Attndaily/details/', Attendance.Attndaily_Details, name='Attndaily_Details'),
    path("remove-attendance/", Attendance.remove_attendance, name="remove_attendance"),
    path('attendance/get_active_leave_codes/', Attendance.get_active_leave_codes, name='get_active_leave_codes'),
    path('attendance/change_leave/', Attendance.change_attendance_leave, name='change_attendance_leave'),


    path("attendance/reprocess/", Attendance.reprocess_attendance, name="reprocess_attendance"),
    path('attendance/lock/', Attendance.lock_attendance, name='lock_attendance'),
    path("attendance/request/", Attendance.request_attendance, name="request_attendance"),
    path("attendance_result/", Attendance.attendance_result, name="attendance_result"),
    path('save_shift_corrections_bulk/', Attendance.save_shift_corrections_bulk, name='save_shift_corrections_bulk'),
    path('save-hours-corrections-bulk/', Attendance.save_hours_corrections_bulk, name='save_hours_corrections_bulk'),
    path('ajax/adjreason-list/', Attendance.get_adjreason_list, name='ajax_adjreason_list'),
    path('attendance/correction/<int:attnid>/', Attendance.get_attendance_correction, name='attendance_correction'),
    path('Attendance_summary/', Attendance.Attendance_summary, name='Attendance_summary'),
    path('Attendance_matrix_A/', Attendance.Attendance_matrix_A, name='Attendance_matrix_A'),
    path('Attendance_alter_direct/', Attendance.Attendance_alter_direct, name='Attendance_alter_direct'),
    path('Extra_machine/', Attendance.Extra_machine, name='Extra_machine'),
    path('Firstday_attendance/', Attendance.Firstday_attendance, name='Firstday_attendance'),
    path('Attnprocess_manual/',Attendance.Attnprocess_manual,name='Attnprocess_manual'),
    # agent 
    path("Agent_master/",agent.Agent,name='Agent_master'),
    path("validate_agentaadhaar/", agent.validate_agentaadhaar, name="validate_agentaadhaar"),
    path('agents/add/', agent.add_agent, name='add_agent'),
    path('editagantdetails/<int:agentid>/', agent.editagantdetails, name='edit_agent_details'),
    path('delete-agent/<str:ids>/', agent.delete_agent, name='delete_agent'),
    path("Agent_documents/",agent.agent_documents,name='agent_documents'),
    path("ajax/get-agents/", agent.ajax_get_agents, name="ajax_get_agents"),
    path("agent-documents/save/", agent.save_agent_document, name="save_agent_document"),
    path('get-locations/', agent.get_locations, name='get_locations'),
    path('get-location-details/', agent.get_location_details, name='get_location_details'),
    path('get-paymodes/', agent.get_paymodes, name='get_paymodes'),
    path('get-ifsc-codes/', agent.get_ifsc_codes, name='get_ifsc_codes'),
    path('get-ifsc-details/', agent.get_ifsc_details, name='get_ifsc_details'),
    path('agent_emp_allocation/', agent.agent_emp_allocation, name='agent_emp_allocation'),
    path('edit_agent_emp_allocation/<int:id>/', agent.Edit_agent_emp_allocation, name='Edit_agent_emp_allocation'),
    path("delete_agent_emp_allocation_bulk/", agent.delete_agent_emp_allocation_bulk, name="delete_agent_emp_allocation_bulk"),
    path('search_employees/', agent.search_employees, name='search_employees'),
    path('search_partners/', agent.search_partners, name='search_partners'),
    path('search_agents/', agent.search_agents, name='search_agents'),
    path('add_agent_emp_allocation/', agent.add_agent_emp_allocation, name='add_agent_emp_allocation'),
    path('check_aadhaar_status/', agent.check_aadhaar_status, name='check_aadhaar_status'),
    path('send_approval_request/', agent.send_approval_request, name='send_approval_request'),
    path('approval_request/', agent.approval_request, name='approval_request'),
    path('approve_employees/', agent.approve_employees, name='approve_employees'),
    path('reject_employees/', agent.reject_employees, name='reject_employees'),
    path('agent_partner_payments/', agent.agent_partner_payments, name='agent_partner_payments'),
    path("make-payment/", agent.make_payment, name="make_payment"),
    path("agent_payment_details/", agent.agent_payment_details, name="agent_payment_details"),   
    path('submit_payments/', agent.submit_payments, name='submit_payments'),


#_________________________________________________________________________________
#    APPROVAL
    path('approvals/attendance/',Approvals.attendance_approval, name='attendance_approval'),
    path("get_attnapprovalstatus/<int:approval_id>/", Approvals.get_attnapprovalstatus, name="get_attnapprovalstatus"),
    path("attendance/bulk-action/", Approvals.attendance_bulk_action, name="attendance_bulk_action"),

    # path('loan-approval/', views.loan_approval, name='loan_approval'), 
    # path('send-birthday-wishes/', send_whatsapp_test.send_today_birthdays, name='send_birthday_wishes'),
    # download templates
    path('download-template/', views.download_template, name='download_template'),

    #_________________________________________________________________________________
    # rough
    path('rough', Attendance.rough,name='rough'),
    path("menu/", Menu.menu, {"section": "Business"}, name="menu_default"),  # default
    path("menu/<str:section>/", Menu.menu, name="menu"),
    path("reportsmenu/<str:section>/", Menu.reportsmenu, name="reportsmenu"),
    path("Approval_menu/<str:section>/",Menu.Approval_menu,name="Approval_menu"),
    path("cms_menu/<str:section>/",Menu.cms_menu,name="cms_menu"),
    
   # ___________ CANTEEN MANAGEMENT SYSTEM (CMS) ___________ #
    path("masters/canteen/", cms.canteen_masters_home, name="canteen_masters_home"),
    
    #meal master section
    path('masters/meal-master/', cms.meal_master, name='meal_master'),
   path('meal-master/api/', cms.meal_master_api, name='meal_master_api_url_name'), 
   
    #meal menu master section
    path('masters/meal-menu/', cms.meal_menu, name='meal_menu'),
    path('masters/save-meal-menu/', cms.save_meal_menu, name='save_meal_menu'),
    
    #guest master section
    path('masters/guest-category-master/', cms.guest_category_master, name='guest_category_master'),
    path('masters/save-guest-category/', cms.save_guest_category, name='save_guest_category'),
    
    
    path("masters/canteen/assets/", cms.canteen_assets, name="canteen_assets"),
    
    
    # Normal Canteen Section
    path("canteen/dashboard/", cms.canteen_dashboard, name="canteen_dashboard"),
   
    path('canteen_dashboard/filter/', cms.filter_meal_details, name='filter_meal_details'),
    path("canteen/summary/", cms.canteen_summary, name="canteen_summary"),
    path("canteen/report/", cms.canteen_report, name="canteen_report"),
    path("canteen/devices/", cms.canteen_devices, name="canteen_devices"),
    
    path("canteen/activities/", cms.canteen_activities, name="canteen_activities"),
    path("canteen/activities/manual-entry/employees/", cms.manual_entry_employees, name="manual_entry_employees"),
    path("canteen/activities/manual-entry/guests/", cms.manual_entry_guests, name="manual_entry_guests"),
    

]






