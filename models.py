from django.contrib.auth.models import AbstractUser, User
from django.db import models

class CustomDateTimeField(models.DateTimeField):
    def db_type(self, connection):
        return 'DATETIME'    

class AttnActadj(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    attnid = models.IntegerField(db_column='AttnID')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    attndt = models.DateField(db_column='Attndt')  # Field name made lowercase.
    shiftcode = models.CharField(db_column='Shiftcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    ocheckin = models.DateTimeField(db_column='OCheckin', blank=True, null=True)  # Field name made lowercase.
    ocheckout = models.DateTimeField(db_column='OCheckout', blank=True, null=True)  # Field name made lowercase.
    ncheckin = models.DateTimeField(db_column='NCheckin', blank=True, null=True)  # Field name made lowercase.
    ncheckout = models.DateTimeField(db_column='NCheckout', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    adjid = models.IntegerField(db_column='AdjID', blank=True, null=True)  # Field name made lowercase.
    remarks = models.CharField(db_column='Remarks', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    regshift = models.DecimalField(db_column='RegShift', max_digits=19, decimal_places=3, blank=True, null=True, editable=False)  # Field name made lowercase.
    regot = models.DecimalField(db_column='RegOT', max_digits=18, decimal_places=3)  # Field name made lowercase.
    bot = models.DecimalField(db_column='BOT', max_digits=18, decimal_places=3)  # Field name made lowercase.
    xot = models.DecimalField(db_column='XOT', max_digits=18, decimal_places=3)  # Field name made lowercase.
    oregshift = models.DecimalField(db_column='ORegshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    oregot = models.DecimalField(db_column='ORegOT', max_digits=18, decimal_places=3)  # Field name made lowercase.
    obot = models.DecimalField(db_column='OBOT', max_digits=18, decimal_places=3)  # Field name made lowercase.
    oxot = models.DecimalField(db_column='OXOT', max_digits=18, decimal_places=3)  # Field name made lowercase.
    ofnshift = models.DecimalField(db_column='OFNshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    oanshift = models.DecimalField(db_column='OANshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    fnshift = models.DecimalField(db_column='FNshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    anshift = models.DecimalField(db_column='ANshift', max_digits=18, decimal_places=3)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Attn_Actadj'

    @property
    def regshift(self):
        return (self.fnshift or 0) + (self.anshift or 0)

class AttnActdaily(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    attndt = models.DateTimeField(db_column='Attndt')  # Field name made lowercase.
    wrkdivid = models.IntegerField(db_column='WrkdivID')  # Field name made lowercase.
    shiftcode = models.CharField(db_column='Shiftcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    checkin = models.DateTimeField(db_column='Checkin', blank=True, null=True)  # Field name made lowercase.
    checkout = models.DateTimeField(db_column='Checkout', blank=True, null=True)  # Field name made lowercase.
    perhrs = models.IntegerField(db_column='Perhrs')  # Field name made lowercase.
    tothrs = models.IntegerField(db_column='Tothrs')  # Field name made lowercase.
    payhrs = models.IntegerField(db_column='Payhrs')  # Field name made lowercase.
    diffhrs = models.IntegerField(db_column='Diffhrs')  # Field name made lowercase.
    fnshift = models.DecimalField(db_column='FNshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    anshift = models.DecimalField(db_column='ANshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    lshift = models.DecimalField(db_column='Lshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    regshift = models.DecimalField(db_column='Regshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    tallow = models.DecimalField(db_column='Tallow', max_digits=18, decimal_places=2)  # Field name made lowercase.
    regot = models.DecimalField(db_column='RegOT', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bot = models.DecimalField(db_column='BOT', max_digits=18, decimal_places=2)  # Field name made lowercase.
    extraot = models.DecimalField(db_column='ExtraOT', max_digits=18, decimal_places=2)  # Field name made lowercase.
    totalot = models.DecimalField(db_column='TotalOT', max_digits=18, decimal_places=2)  # Field name made lowercase.
    la = models.IntegerField(db_column='LA')  # Field name made lowercase.
    ed = models.IntegerField(db_column='ED')  # Field name made lowercase.
    mustattn = models.CharField(db_column='Mustattn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isintimatedleave = models.BooleanField(db_column='IsIntimatedLeave')  # Field name made lowercase.
    islock = models.BooleanField(db_column='Islock')  # Field name made lowercase.
    wgen = models.BooleanField(db_column='Wgen')  # Field name made lowercase.
    mgen = models.BooleanField(db_column='Mgen')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    anlcode = models.CharField(db_column='ANLcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    fnlcode = models.CharField(db_column='FNLcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    totshift = models.DecimalField(db_column='Totshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    extmachine = models.DecimalField(db_column='Extmachine', max_digits=18, decimal_places=2)  # Field name made lowercase.
    extallow = models.DecimalField(db_column='Extallow', max_digits=18, decimal_places=2)  # Field name made lowercase.
    compshift = models.DecimalField(db_column='Compshift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    compot = models.DecimalField(db_column='Compot', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Attn_Actdaily'


class AttnBdaily(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    attndt = models.DateTimeField(db_column='Attndt')  # Field name made lowercase.
    wrkdivid = models.IntegerField(db_column='WrkdivID')  # Field name made lowercase.
    shiftcode = models.CharField(db_column='Shiftcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    checkin = models.DateTimeField(db_column='Checkin', blank=True, null=True)  # Field name made lowercase.
    checkout = models.DateTimeField(db_column='Checkout', blank=True, null=True)  # Field name made lowercase.
    perhrs = models.IntegerField(db_column='Perhrs')  # Field name made lowercase.
    tothrs = models.IntegerField(db_column='Tothrs')  # Field name made lowercase.
    lcode = models.CharField(db_column='Lcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    lshift = models.DecimalField(db_column='Lshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    regshift = models.DecimalField(db_column='Regshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    tallow = models.DecimalField(db_column='Tallow', max_digits=18, decimal_places=2)  # Field name made lowercase.
    regot = models.IntegerField(db_column='RegOT')  # Field name made lowercase.
    la = models.IntegerField(db_column='LA')  # Field name made lowercase.
    ed = models.IntegerField(db_column='ED')  # Field name made lowercase.
    laded = models.IntegerField(db_column='Laded')  # Field name made lowercase.
    edded = models.IntegerField(db_column='Edded')  # Field name made lowercase.
    mustattn = models.CharField(db_column='Mustattn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isintimatedleave = models.BooleanField(db_column='IsIntimatedLeave')  # Field name made lowercase.
    islock = models.BooleanField(db_column='Islock')  # Field name made lowercase.
    wgen = models.BooleanField(db_column='Wgen')  # Field name made lowercase.
    mgen = models.BooleanField(db_column='Mgen')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    break1 = models.DateTimeField(db_column='Break1', blank=True, null=True)  # Field name made lowercase.
    break2 = models.DateTimeField(db_column='Break2', blank=True, null=True)  # Field name made lowercase.
    fnshift = models.DecimalField(db_column='FNshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    anshift = models.DecimalField(db_column='ANshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    fnlcode = models.CharField(db_column='FNLcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    anlcode = models.CharField(db_column='ANLcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Attn_Bdaily'


class AttnDaily(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    attndt = models.DateTimeField(db_column='Attndt')  # Field name made lowercase.
    wrkdivid = models.IntegerField(db_column='WrkdivID')  # Field name made lowercase.
    shiftcode = models.CharField(db_column='Shiftcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    checkin = models.DateTimeField(db_column='Checkin', blank=True, null=True)  # Field name made lowercase.
    checkout = models.DateTimeField(db_column='Checkout', blank=True, null=True)  # Field name made lowercase.
    perhrs = models.IntegerField(db_column='Perhrs')  # Field name made lowercase.
    tothrs = models.IntegerField(db_column='Tothrs', blank=True, null=True)  # Field name made lowercase.
    lshift = models.DecimalField(db_column='Lshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    regshift = models.DecimalField(db_column='Regshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    tallow = models.DecimalField(db_column='Tallow', max_digits=18, decimal_places=2)  # Field name made lowercase.
    regot = models.IntegerField(db_column='RegOT')  # Field name made lowercase.
    la = models.IntegerField(db_column='LA')  # Field name made lowercase.
    ed = models.IntegerField(db_column='ED')  # Field name made lowercase.
    laded = models.IntegerField(db_column='Laded')  # Field name made lowercase.
    edded = models.IntegerField(db_column='Edded')  # Field name made lowercase.
    mustattn = models.CharField(db_column='Mustattn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isintimatedleave = models.BooleanField(db_column='IsIntimatedLeave')  # Field name made lowercase.
    islock = models.BooleanField(db_column='Islock')  # Field name made lowercase.
    wgen = models.BooleanField(db_column='Wgen')  # Field name made lowercase.
    mgen = models.BooleanField(db_column='Mgen')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    break1 = models.DateTimeField(db_column='Break1', blank=True, null=True)  # Field name made lowercase.
    break2 = models.DateTimeField(db_column='Break2', blank=True, null=True)  # Field name made lowercase.
    fnshift = models.DecimalField(db_column='FNshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    anshift = models.DecimalField(db_column='ANshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    fnlcode = models.CharField(db_column='FNLcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    anlcode = models.CharField(db_column='ANLcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Attn_Daily'


class AttnHostel(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    attndt = models.DateTimeField(db_column='Attndt')  # Field name made lowercase.
    attn = models.CharField(db_column='Attn', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    islock = models.BooleanField(db_column='Islock')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Attn_Hostel'




class AttnProcess(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    attndt = models.DateTimeField(db_column='Attndt')  # Field name made lowercase.
    attninreg = models.BooleanField(db_column='Attninreg')  # Field name made lowercase.
    rot = models.IntegerField(db_column='ROT')  # Field name made lowercase.
    bot = models.IntegerField(db_column='BOT')  # Field name made lowercase.
    isprocessed = models.BooleanField(db_column='Isprocessed')  # Field name made lowercase.
    iscompleted = models.BooleanField(db_column='Iscompleted')  # Field name made lowercase.
    completeddt = models.DateTimeField(db_column='Completeddt', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Attn_Process'


class AttnPunchdata(models.Model):
    unitid = models.CharField(db_column='UnitID', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    empcode = models.CharField(db_column='EmpCode', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    punch = models.DateTimeField(db_column='Punch', blank=True, null=True)  # Field name made lowercase.
    dt = models.DateTimeField(db_column='Dt', blank=True, null=True)  # Field name made lowercase.
    place = models.CharField(db_column='Place', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    stat = models.CharField(db_column='Stat', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Attn_PunchData'


class AttnWsummary(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    weekid = models.IntegerField(db_column='WeekID')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    fromdt = models.DateTimeField(db_column='Fromdt')  # Field name made lowercase.
    todt = models.DateTimeField(db_column='Todt')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    pr = models.DecimalField(db_column='PR', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ab = models.DecimalField(db_column='AB', max_digits=18, decimal_places=2)  # Field name made lowercase.
    cl = models.DecimalField(db_column='CL', max_digits=18, decimal_places=2)  # Field name made lowercase.
    el = models.DecimalField(db_column='EL', max_digits=18, decimal_places=2)  # Field name made lowercase.
    nf = models.DecimalField(db_column='NF', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ml = models.DecimalField(db_column='ML', max_digits=18, decimal_places=2)  # Field name made lowercase.
    pl = models.DecimalField(db_column='PL', max_digits=18, decimal_places=2)  # Field name made lowercase.
    sl = models.DecimalField(db_column='SL', max_digits=18, decimal_places=2)  # Field name made lowercase.
    lo = models.DecimalField(db_column='LO', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wo = models.DecimalField(db_column='WO', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ol = models.DecimalField(db_column='OL', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wwo = models.DecimalField(db_column='WWO', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wnh = models.DecimalField(db_column='WNH', max_digits=18, decimal_places=2)  # Field name made lowercase.
    othrs = models.IntegerField(db_column='OThrs')  # Field name made lowercase.
    otdays = models.IntegerField(db_column='OTdays')  # Field name made lowercase.
    la = models.IntegerField(db_column='LA')  # Field name made lowercase.
    ed = models.IntegerField(db_column='ED')  # Field name made lowercase.
    ladays = models.IntegerField(db_column='LAdays')  # Field name made lowercase.
    eddays = models.IntegerField(db_column='EDdays')  # Field name made lowercase.
    intimatedleaves = models.DecimalField(db_column='Intimatedleaves', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bot = models.IntegerField(db_column='BOT')  # Field name made lowercase.
    xshift = models.DecimalField(db_column='Xshift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    xot = models.IntegerField(db_column='XOT')  # Field name made lowercase.
    laded = models.IntegerField(db_column='LAded')  # Field name made lowercase.
    edded = models.IntegerField(db_column='EDded')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Attn_Wsummary'


class BioFacedata(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    mcid = models.IntegerField(db_column='Mcid')  # Field name made lowercase.
    enrollno = models.CharField(db_column='Enrollno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    cardno = models.CharField(db_column='CardNo', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    faceindex = models.IntegerField(db_column='FaceIndex')  # Field name made lowercase.
    face = models.TextField(db_column='Face', db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    ipaddr = models.CharField(db_column='Ipaddr', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ilength = models.IntegerField(db_column='iLength')  # Field name made lowercase.
    isenabled = models.BooleanField(db_column='IsEnabled')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Bio_FaceData'


class CostingSummary(models.Model):
    empid = models.IntegerField(db_column='EmpID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    mfrom = models.DateTimeField(db_column='Mfrom')  # Field name made lowercase.
    mto = models.DateTimeField(db_column='Mto')  # Field name made lowercase.
    rsal = models.DecimalField(db_column='Rsal', max_digits=18, decimal_places=2)  # Field name made lowercase.
    xsal = models.DecimalField(db_column='Xsal', max_digits=18, decimal_places=2)  # Field name made lowercase.
    pfsal = models.DecimalField(db_column='PFsal', max_digits=18, decimal_places=2)  # Field name made lowercase.
    pr = models.DecimalField(db_column='PR', max_digits=18, decimal_places=2)  # Field name made lowercase.
    nh = models.DecimalField(db_column='NH', max_digits=18, decimal_places=2)  # Field name made lowercase.
    pl = models.DecimalField(db_column='PL', max_digits=18, decimal_places=2)  # Field name made lowercase.
    rot = models.DecimalField(db_column='ROT', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bot = models.DecimalField(db_column='BOT', max_digits=18, decimal_places=2)  # Field name made lowercase.
    xot = models.DecimalField(db_column='XOT', max_digits=18, decimal_places=2)  # Field name made lowercase.
    regamt = models.DecimalField(db_column='Regamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    xamt = models.DecimalField(db_column='Xamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    diffamt = models.DecimalField(db_column='Diffamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    erpf = models.DecimalField(db_column='ErPF', max_digits=18, decimal_places=2)  # Field name made lowercase.
    eresi = models.DecimalField(db_column='ErESI', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bns = models.DecimalField(db_column='Bns', max_digits=18, decimal_places=2)  # Field name made lowercase.
    el = models.DecimalField(db_column='EL', max_digits=18, decimal_places=2)  # Field name made lowercase.
    gratuity = models.DecimalField(db_column='Gratuity', max_digits=18, decimal_places=2)  # Field name made lowercase.
    hostelexp = models.DecimalField(db_column='Hostelexp', max_digits=18, decimal_places=2)  # Field name made lowercase.
    transexp = models.DecimalField(db_column='Transexp', max_digits=18, decimal_places=2)  # Field name made lowercase.
    otherexp = models.DecimalField(db_column='Otherexp', max_digits=18, decimal_places=2)  # Field name made lowercase.
    totalexp = models.DecimalField(db_column='Totalexp', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Costing_Summary'


class Crdata(models.Model):
    id = models.IntegerField(db_column='ID', primary_key=True)  # Field name made lowercase.
    eno = models.CharField(db_column='Eno', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    logdatetime = models.DateTimeField(db_column='Logdatetime')  # Field name made lowercase.
    clogdatetime = models.DateTimeField(db_column='Clogdatetime', blank=True, null=True)  # Field name made lowercase.
    shiftstart = models.DateTimeField(db_column='Shiftstart', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    shiftcode = models.CharField(db_column='Shiftcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Crdata'


class Devicecommands(models.Model):
    devicecommandid = models.AutoField(db_column='DeviceCommandId', primary_key=True)  # Field name made lowercase.
    title = models.CharField(db_column='Title', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    devicecommand = models.TextField(db_column='DeviceCommand', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    serialnumber = models.CharField(db_column='SerialNumber', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    type = models.CharField(db_column='Type', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    creationdate = models.DateTimeField(db_column='CreationDate', blank=True, null=True)  # Field name made lowercase.
    executiondate = models.DateTimeField(db_column='ExecutionDate', blank=True, null=True)  # Field name made lowercase.
    devicecommandface = models.TextField(db_column='DeviceCommandFace', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'DeviceCommands'


class Empmcinfo(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    eno = models.CharField(db_column='Eno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    mcno = models.IntegerField(db_column='Mcno')  # Field name made lowercase.
    ipaddr = models.CharField(db_column='Ipaddr', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'EmpMcInfo'


class EmpNotifications(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    title = models.CharField(db_column='Title', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    message = models.TextField(db_column='Message', db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    created_at = models.DateTimeField(db_column='Created_at', blank=True, null=True)  # Field name made lowercase.
    created_by = models.CharField(max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS')
    is_active = models.BooleanField(db_column='Is_active', blank=True, null=True)  # Field name made lowercase.
    expiry_date = models.DateTimeField(db_column='Expiry_date', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Emp_Notifications'


class EntAbonus(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    bnsyear = models.IntegerField(db_column='Bnsyear')  # Field name made lowercase.
    bfrom = models.DateTimeField(db_column='Bfrom')  # Field name made lowercase.
    bto = models.DateTimeField(db_column='Bto')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    wage = models.DecimalField(db_column='Wage', max_digits=18, decimal_places=2)  # Field name made lowercase.
    pper = models.DecimalField(db_column='Pper', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bper = models.DecimalField(db_column='Bper', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m1days = models.DecimalField(db_column='M1days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m1amt = models.DecimalField(db_column='M1amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m2days = models.DecimalField(db_column='M2days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m2amt = models.DecimalField(db_column='M2amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m3days = models.DecimalField(db_column='M3days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m3amt = models.DecimalField(db_column='M3amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m4days = models.DecimalField(db_column='M4days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m4amt = models.DecimalField(db_column='M4amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m5days = models.DecimalField(db_column='M5days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m5amt = models.DecimalField(db_column='M5amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m6days = models.DecimalField(db_column='M6days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m6amt = models.DecimalField(db_column='M6amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m7days = models.DecimalField(db_column='M7days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m7amt = models.DecimalField(db_column='M7amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m8days = models.DecimalField(db_column='M8days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m8amt = models.DecimalField(db_column='M8amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m9days = models.DecimalField(db_column='M9days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m9amt = models.DecimalField(db_column='M9amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m10days = models.DecimalField(db_column='M10days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m10amt = models.DecimalField(db_column='M10amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m11days = models.DecimalField(db_column='M11days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m11amt = models.DecimalField(db_column='M11amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m12days = models.DecimalField(db_column='M12days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m12amt = models.DecimalField(db_column='M12amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    totdays = models.DecimalField(db_column='Totdays', max_digits=29, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    totearnamt = models.DecimalField(db_column='TotEarnamt', max_digits=29, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    bnsamt = models.DecimalField(db_column='Bnsamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    exgamt = models.DecimalField(db_column='Exgamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    eldays = models.DecimalField(db_column='Eldays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    elamt = models.DecimalField(db_column='Elamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    netamt = models.DecimalField(db_column='Netamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    awage = models.DecimalField(db_column='Awage', max_digits=18, decimal_places=2)  # Field name made lowercase.
    adays = models.DecimalField(db_column='Adays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    apper = models.DecimalField(db_column='Apper', max_digits=18, decimal_places=2)  # Field name made lowercase.
    abper = models.DecimalField(db_column='Abper', max_digits=18, decimal_places=2)  # Field name made lowercase.
    actearn = models.DecimalField(db_column='Actearn', max_digits=18, decimal_places=2)  # Field name made lowercase.
    actbnsamt = models.DecimalField(db_column='Actbnsamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    aeldays = models.DecimalField(db_column='Aeldays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    aelamt = models.DecimalField(db_column='Aelamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    anetamt = models.DecimalField(db_column='Anetamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    islock = models.BooleanField(db_column='Islock')  # Field name made lowercase.
    isalock = models.BooleanField(db_column='Isalock')  # Field name made lowercase.
    cldays = models.DecimalField(db_column='Cldays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    clamt = models.DecimalField(db_column='Clamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    paystat = models.BooleanField(db_column='Paystat')  # Field name made lowercase.
    releasestatus = models.CharField(db_column='Releasestatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    slength = models.IntegerField(db_column='Slength')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_ABonus'


class EntAincrement(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    reqdt = models.DateTimeField(db_column='Reqdt')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    effdt = models.DateTimeField(db_column='Effdt')  # Field name made lowercase.
    inctype = models.CharField(db_column='Inctype', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    reason = models.CharField(db_column='Reason', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    incmode = models.CharField(db_column='Incmode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    oa01 = models.DecimalField(db_column='OA01', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oa02 = models.DecimalField(db_column='OA02', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oa03 = models.DecimalField(db_column='OA03', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oa04 = models.DecimalField(db_column='OA04', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oa05 = models.DecimalField(db_column='OA05', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oa12 = models.DecimalField(db_column='OA12', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oa13 = models.DecimalField(db_column='OA13', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oa14 = models.DecimalField(db_column='OA14', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oa15 = models.DecimalField(db_column='OA15', max_digits=18, decimal_places=2)  # Field name made lowercase.
    otot = models.DecimalField(db_column='OTOT', max_digits=26, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    ia01 = models.DecimalField(db_column='IA01', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ia02 = models.DecimalField(db_column='IA02', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ia03 = models.DecimalField(db_column='IA03', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ia04 = models.DecimalField(db_column='IA04', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ia05 = models.DecimalField(db_column='IA05', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ia12 = models.DecimalField(db_column='IA12', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ia13 = models.DecimalField(db_column='IA13', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ia14 = models.DecimalField(db_column='IA14', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ia15 = models.DecimalField(db_column='IA15', max_digits=18, decimal_places=2)  # Field name made lowercase.
    itot = models.DecimalField(db_column='ITOT', max_digits=26, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    rtot = models.DecimalField(db_column='RTOT', max_digits=18, decimal_places=2)  # Field name made lowercase.
    appstatus = models.CharField(db_column='Appstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_AIncrement'


class EntAbstract(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    fromdt = models.DateTimeField(db_column='Fromdt')  # Field name made lowercase.
    todt = models.DateTimeField(db_column='Todt')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    scatgid = models.IntegerField(db_column='ScatgID')  # Field name made lowercase.
    catgname = models.CharField(db_column='Catgname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    noofemp = models.IntegerField(db_column='Noofemp')  # Field name made lowercase.
    basicda = models.DecimalField(db_column='Basicda', max_digits=18, decimal_places=2)  # Field name made lowercase.
    hra = models.DecimalField(db_column='Hra', max_digits=18, decimal_places=2)  # Field name made lowercase.
    allowance = models.DecimalField(db_column='Allowance', max_digits=18, decimal_places=2)  # Field name made lowercase.
    incentives = models.DecimalField(db_column='Incentives', max_digits=18, decimal_places=2)  # Field name made lowercase.
    otamt = models.DecimalField(db_column='OTamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    gramt = models.DecimalField(db_column='Gramt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    pf = models.DecimalField(db_column='PF', max_digits=18, decimal_places=2)  # Field name made lowercase.
    esi = models.DecimalField(db_column='ESI', max_digits=18, decimal_places=2)  # Field name made lowercase.
    adavnce = models.DecimalField(db_column='Adavnce', max_digits=18, decimal_places=2)  # Field name made lowercase.
    loan = models.DecimalField(db_column='Loan', max_digits=18, decimal_places=2)  # Field name made lowercase.
    proftax = models.DecimalField(db_column='Proftax', max_digits=18, decimal_places=2)  # Field name made lowercase.
    lwf = models.DecimalField(db_column='LWF', max_digits=18, decimal_places=2)  # Field name made lowercase.
    canteen = models.DecimalField(db_column='Canteen', max_digits=18, decimal_places=2)  # Field name made lowercase.
    tds = models.DecimalField(db_column='TDS', max_digits=18, decimal_places=2)  # Field name made lowercase.
    other = models.DecimalField(db_column='Other', max_digits=18, decimal_places=2)  # Field name made lowercase.
    vpf = models.DecimalField(db_column='VPF', max_digits=18, decimal_places=2)  # Field name made lowercase.
    dtot = models.DecimalField(db_column='Dtot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ntot = models.DecimalField(db_column='Ntot', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Abstract'


class EntAddress(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    atype = models.CharField(db_column='Atype', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    platno = models.CharField(db_column='Platno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    streetname = models.CharField(db_column='Streetname', max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    townname = models.CharField(db_column='Townname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    locid = models.IntegerField(db_column='LocID', blank=True, null=True)  # Field name made lowercase.
    locname = models.CharField(db_column='Locname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    talukname = models.CharField(db_column='Talukname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    districtname = models.CharField(db_column='Districtname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    statename = models.CharField(db_column='Statename', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    countryname = models.CharField(db_column='Countryname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    nationality = models.CharField(db_column='Nationality', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pincode = models.CharField(db_column='Pincode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    nativeps = models.CharField(db_column='NativePS', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    docname = models.TextField(db_column='Docname', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    appstatus = models.CharField(db_column='Appstatus', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Address'


class EntAgentfundtfr(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    agentid = models.IntegerField(db_column='AgentID')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID', blank=True, null=True)  # Field name made lowercase.
    trndt = models.DateTimeField(db_column='Trndt')  # Field name made lowercase.
    trntype = models.CharField(db_column='Trntype', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    transamt = models.DecimalField(db_column='Transamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    appstatus = models.CharField(db_column='Appstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    remarks = models.CharField(db_column='Remarks', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    paidamt = models.DecimalField(db_column='Paidamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    balamt = models.DecimalField(db_column='Balamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Agentfundtfr'


class EntAgentpayment(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    transdt = models.DateTimeField(db_column='Transdt')  # Field name made lowercase.
    transtype = models.CharField(db_column='Transtype', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    reftype = models.CharField(db_column='Reftype', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    refid = models.IntegerField(db_column='RefID')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    payid = models.IntegerField(db_column='PayID')  # Field name made lowercase.
    bankcode = models.CharField(db_column='Bankcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ifscode = models.CharField(db_column='IFScode', max_length=11, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bankacno = models.CharField(db_column='Bankacno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    branchname = models.CharField(db_column='Branchname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    paiddt = models.DateTimeField(db_column='Paiddt', blank=True, null=True)  # Field name made lowercase.
    transamt = models.DecimalField(db_column='Transamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    releasestatus = models.CharField(db_column='Releasestatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    paidstatus = models.CharField(db_column='Paidstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Agentpayment'


class EntApproval(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    tblname = models.CharField(db_column='Tblname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    tbldesc = models.CharField(db_column='Tbldesc', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID', blank=True, null=True)  # Field name made lowercase.
    refid = models.IntegerField(db_column='RefID')  # Field name made lowercase.
    orglevel = models.IntegerField(db_column='Orglevel')  # Field name made lowercase.
    parentlevel = models.IntegerField(db_column='Parentlevel')  # Field name made lowercase.
    appstatus = models.CharField(db_column='Appstatus', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    appcomments = models.CharField(db_column='Appcomments', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Approval'


class EntBonus(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    bnsyear = models.IntegerField(db_column='Bnsyear')  # Field name made lowercase.
    bfrom = models.DateTimeField(db_column='Bfrom')  # Field name made lowercase.
    bto = models.DateTimeField(db_column='Bto')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    wage = models.DecimalField(db_column='Wage', max_digits=18, decimal_places=2)  # Field name made lowercase.
    pper = models.DecimalField(db_column='Pper', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bper = models.DecimalField(db_column='Bper', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m1days = models.DecimalField(db_column='M1days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m1amt = models.DecimalField(db_column='M1amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m2days = models.DecimalField(db_column='M2days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m2amt = models.DecimalField(db_column='M2amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m3days = models.DecimalField(db_column='M3days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m3amt = models.DecimalField(db_column='M3amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m4days = models.DecimalField(db_column='M4days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m4amt = models.DecimalField(db_column='M4amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m5days = models.DecimalField(db_column='M5days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m5amt = models.DecimalField(db_column='M5amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m6days = models.DecimalField(db_column='M6days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m6amt = models.DecimalField(db_column='M6amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m7days = models.DecimalField(db_column='M7days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m7amt = models.DecimalField(db_column='M7amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m8days = models.DecimalField(db_column='M8days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m8amt = models.DecimalField(db_column='M8amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m9days = models.DecimalField(db_column='M9days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m9amt = models.DecimalField(db_column='M9amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m10days = models.DecimalField(db_column='M10days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m10amt = models.DecimalField(db_column='M10amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m11days = models.DecimalField(db_column='M11days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m11amt = models.DecimalField(db_column='M11amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m12days = models.DecimalField(db_column='M12days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m12amt = models.DecimalField(db_column='M12amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    totdays = models.DecimalField(db_column='Totdays', max_digits=29, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    totearnamt = models.DecimalField(db_column='TotEarnamt', max_digits=29, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    bnsamt = models.DecimalField(db_column='Bnsamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    exgamt = models.DecimalField(db_column='Exgamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    eldays = models.DecimalField(db_column='Eldays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    elamt = models.DecimalField(db_column='Elamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    netamt = models.DecimalField(db_column='Netamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    awage = models.DecimalField(db_column='Awage', max_digits=18, decimal_places=2)  # Field name made lowercase.
    adays = models.DecimalField(db_column='Adays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    apper = models.DecimalField(db_column='Apper', max_digits=18, decimal_places=2)  # Field name made lowercase.
    abper = models.DecimalField(db_column='Abper', max_digits=18, decimal_places=2)  # Field name made lowercase.
    actearn = models.DecimalField(db_column='Actearn', max_digits=18, decimal_places=2)  # Field name made lowercase.
    actbnsamt = models.DecimalField(db_column='Actbnsamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    aeldays = models.DecimalField(db_column='Aeldays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    aelamt = models.DecimalField(db_column='Aelamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    anetamt = models.DecimalField(db_column='Anetamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    islock = models.BooleanField(db_column='Islock')  # Field name made lowercase.
    isalock = models.BooleanField(db_column='Isalock')  # Field name made lowercase.
    cldays = models.DecimalField(db_column='Cldays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    clamt = models.DecimalField(db_column='Clamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    paystat = models.BooleanField(db_column='Paystat')  # Field name made lowercase.
    releasestatus = models.CharField(db_column='Releasestatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    slength = models.IntegerField(db_column='Slength')  # Field name made lowercase.
    sdays = models.DecimalField(db_column='Sdays', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Bonus'


class EntDeductions(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    dedcode = models.CharField(db_column='Dedcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    dedamt = models.DecimalField(db_column='Dedamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    dedfrom = models.DateTimeField(db_column='Dedfrom')  # Field name made lowercase.
    status = models.BooleanField(db_column='Status')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Deductions'


class EntEmpAttninc(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    smonth = models.DateTimeField(db_column='Smonth')  # Field name made lowercase.
    mstart = models.DateTimeField(db_column='MStart')  # Field name made lowercase.
    mend = models.DateTimeField(db_column='Mend')  # Field name made lowercase.
    attninsamt = models.DecimalField(db_column='Attninsamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wgen = models.BooleanField(db_column='Wgen')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Emp_Attninc'


class EntEmpExpenses(models.Model):
    claimid = models.AutoField(db_column='ClaimID', primary_key=True)  # Field name made lowercase.
    claimdt = models.DateField(db_column='Claimdt')  # Field name made lowercase.
    empid = models.CharField(db_column='EmpID', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    expid = models.IntegerField(db_column='ExpID')  # Field name made lowercase.
    claimamount = models.DecimalField(db_column='Claimamount', max_digits=10, decimal_places=2)  # Field name made lowercase.
    documents = models.CharField(db_column='Documents', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    description = models.TextField(db_column='Description', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    appstatus = models.CharField(db_column='Appstatus', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    appamount = models.DecimalField(db_column='Appamount', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    remarks = models.TextField(db_column='Remarks', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    paidamount = models.DecimalField(db_column='Paidamount', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updateby = models.CharField(db_column='Updateby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updatedate = models.DateTimeField(db_column='Updatedate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Emp_Expenses'


class EntEmpHistory(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    eventdate = models.DateTimeField(db_column='Eventdate')  # Field name made lowercase.
    eventname = models.CharField(db_column='Eventname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    eventdesc = models.TextField(db_column='Eventdesc', db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Emp_History'


class EntEmpLeaveappl(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    lfrom = models.DateTimeField(db_column='LFrom')  # Field name made lowercase.
    lto = models.DateTimeField(db_column='Lto')  # Field name made lowercase.
    fnlcode = models.CharField(db_column='FNLcode', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    anlcode = models.CharField(db_column='ANLcode', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    leavebal = models.DecimalField(db_column='Leavebal', max_digits=18, decimal_places=2)  # Field name made lowercase.
    fromfn = models.BooleanField(db_column='FromFN')  # Field name made lowercase.
    froman = models.BooleanField(db_column='FromAN')  # Field name made lowercase.
    tofn = models.BooleanField(db_column='ToFN')  # Field name made lowercase.
    toan = models.BooleanField(db_column='ToAN')  # Field name made lowercase.
    totldays = models.DecimalField(db_column='Totldays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    appstatus = models.CharField(db_column='Appstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    attachment = models.CharField(max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    description = models.CharField(max_length=200, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    lcode = models.CharField(db_column='Lcode', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Emp_Leaveappl'

class EntEmpLeavedetails(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    laid = models.IntegerField(db_column='LAID')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    ldate = models.DateTimeField(db_column='Ldate')  # Field name made lowercase.
    fnlcode = models.CharField(db_column='FNLcode', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    anlcode = models.CharField(db_column='ANLcode', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    fn = models.BooleanField(db_column='FN')  # Field name made lowercase.
    an = models.BooleanField(db_column='AN')  # Field name made lowercase.
    appstatus = models.TextField(db_column='Appstatus', db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Emp_Leavedetails'


class EntEmpOnlineattendance(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.CharField(db_column='EmpID', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    attnlog = models.DateTimeField()
    clientid = models.IntegerField(db_column='ClientID', blank=True, null=True)  # Field name made lowercase.
    mcstatus = models.CharField(max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    geolocation = models.CharField(max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    geolatitude = models.DecimalField(max_digits=10, decimal_places=7, blank=True, null=True)
    gelongitude = models.DecimalField(max_digits=10, decimal_places=7, blank=True, null=True)
    reason = models.CharField(max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    appstatus = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')
    createdby = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    createddate = models.DateTimeField(blank=True, null=True)
    updatedby = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    updateddate = models.DateTimeField(blank=True, null=True)
    remarks = models.CharField(max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Ent_Emp_Onlineattendance'


class EntEncash(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    enyear = models.IntegerField(db_column='Enyear')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    fromdate = models.DateTimeField(db_column='Fromdate')  # Field name made lowercase.
    todate = models.DateTimeField(db_column='Todate')  # Field name made lowercase.
    wage = models.DecimalField(db_column='Wage', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wdays = models.DecimalField(db_column='Wdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    eldays = models.DecimalField(db_column='ELdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    elamt = models.DecimalField(db_column='ELamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    netamt = models.DecimalField(db_column='Netamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    appstatus = models.CharField(db_column='Appstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    releasestatus = models.CharField(db_column='Releasestatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    payid = models.IntegerField(db_column='PayID', blank=True, null=True)  # Field name made lowercase.
    paydate = models.DateTimeField(db_column='Paydate', blank=True, null=True)  # Field name made lowercase.
    utrno = models.CharField(db_column='UTRno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    paidstatus = models.CharField(db_column='Paidstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    bankcode = models.CharField(db_column='Bankcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ifscode = models.CharField(db_column='IFScode', max_length=11, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bankacno = models.CharField(db_column='Bankacno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    branchname = models.CharField(db_column='Branchname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    m1days = models.DecimalField(db_column='M1days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m2days = models.DecimalField(db_column='M2days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m3days = models.DecimalField(db_column='M3days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m4days = models.DecimalField(db_column='M4days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m5days = models.DecimalField(db_column='M5days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m6days = models.DecimalField(db_column='M6days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m7days = models.DecimalField(db_column='M7days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m8days = models.DecimalField(db_column='M8days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m9days = models.DecimalField(db_column='M9days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m10days = models.DecimalField(db_column='M10days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m11days = models.DecimalField(db_column='M11days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m12days = models.DecimalField(db_column='M12days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    amtinwords = models.TextField(db_column='Amtinwords', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Encash'


class EntExit(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    reqdt = models.DateField(db_column='Reqdt')  # Field name made lowercase.
    dol = models.DateField(db_column='Dol')  # Field name made lowercase.
    lreasonactid = models.IntegerField(db_column='LreasonactID', blank=True, null=True)  # Field name made lowercase.
    lreasonstatid = models.IntegerField(db_column='LreasonstatID', blank=True, null=True)  # Field name made lowercase.
    remarks = models.TextField(db_column='Remarks', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    appstatus = models.CharField(db_column='Appstatus', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    settlementid = models.IntegerField(db_column='SettlementID', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Exit'


class EntForm15(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    smonthid = models.IntegerField(db_column='SmonthID')  # Field name made lowercase.
    mstart = models.DateTimeField(db_column='Mstart')  # Field name made lowercase.
    mend = models.DateTimeField(db_column='Mend')  # Field name made lowercase.
    fl = models.DecimalField(db_column='FL', max_digits=18, decimal_places=2)  # Field name made lowercase.
    el = models.DecimalField(db_column='EL', max_digits=18, decimal_places=2)  # Field name made lowercase.
    cl = models.DecimalField(db_column='CL', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ml = models.DecimalField(db_column='ML', max_digits=18, decimal_places=2)  # Field name made lowercase.
    sl = models.DecimalField(db_column='SL', max_digits=18, decimal_places=2)  # Field name made lowercase.
    es = models.DecimalField(db_column='ES', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wo = models.DecimalField(db_column='WO', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ol = models.DecimalField(db_column='OL', max_digits=18, decimal_places=2)  # Field name made lowercase.
    tshift = models.DecimalField(db_column='Tshift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    opl = models.DecimalField(db_column='OPL', max_digits=18, decimal_places=2)  # Field name made lowercase.
    cll = models.DecimalField(db_column='CLL', max_digits=18, decimal_places=2)  # Field name made lowercase.
    nsal = models.DecimalField(db_column='Nsal', max_digits=18, decimal_places=2)  # Field name made lowercase.
    lsal = models.DecimalField(db_column='Lsal', max_digits=18, decimal_places=2)  # Field name made lowercase.
    remarks = models.CharField(db_column='Remarks', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    grtot = models.DecimalField(db_column='Grtot', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Form15'


class EntHostelexit(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    hostelid = models.IntegerField(db_column='HostelID')  # Field name made lowercase.
    buildingid = models.IntegerField(db_column='BuildingID')  # Field name made lowercase.
    floorid = models.IntegerField(db_column='FloorID')  # Field name made lowercase.
    roomid = models.IntegerField(db_column='RoomID')  # Field name made lowercase.
    dol = models.DateTimeField(db_column='Dol')  # Field name made lowercase.
    lreasonid = models.IntegerField(db_column='LreasonID')  # Field name made lowercase.
    comments = models.CharField(db_column='Comments', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    appstatus = models.CharField(db_column='Appstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Hostelexit'


class EntHostelinout(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    outdt = models.DateTimeField(db_column='Outdt')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    outtime = models.DateTimeField(db_column='Outtime')  # Field name made lowercase.
    outreason = models.CharField(db_column='Outreason', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    indt = models.DateTimeField(db_column='Indt', blank=True, null=True)  # Field name made lowercase.
    diffdays = models.IntegerField(db_column='Diffdays')  # Field name made lowercase.
    delayreason = models.CharField(db_column='Delayreason', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Hostelinout'


class EntIncrement(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)
    reqdt = models.DateTimeField(db_column='Reqdt')
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')
    empid = models.IntegerField(db_column='EmpID')
    effdt = models.DateTimeField(db_column='Effdt')
    inctype = models.CharField(db_column='Inctype', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')
    reason = models.CharField(db_column='Reason', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    incmode = models.CharField(db_column='Incmode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')

    # Actual fields
    oa01 = models.DecimalField(db_column='OA01', max_digits=18, decimal_places=2)
    oa02 = models.DecimalField(db_column='OA02', max_digits=18, decimal_places=2)
    oa03 = models.DecimalField(db_column='OA03', max_digits=18, decimal_places=2)
    oa04 = models.DecimalField(db_column='OA04', max_digits=18, decimal_places=2)
    oa05 = models.DecimalField(db_column='OA05', max_digits=18, decimal_places=2)
    oa12 = models.DecimalField(db_column='OA12', max_digits=18, decimal_places=2)
    oa13 = models.DecimalField(db_column='OA13', max_digits=18, decimal_places=2)
    oa14 = models.DecimalField(db_column='OA14', max_digits=18, decimal_places=2)
    oa15 = models.DecimalField(db_column='OA15', max_digits=18, decimal_places=2)

    ia01 = models.DecimalField(db_column='IA01', max_digits=18, decimal_places=2)
    ia02 = models.DecimalField(db_column='IA02', max_digits=18, decimal_places=2)
    ia03 = models.DecimalField(db_column='IA03', max_digits=18, decimal_places=2)
    ia04 = models.DecimalField(db_column='IA04', max_digits=18, decimal_places=2)
    ia05 = models.DecimalField(db_column='IA05', max_digits=18, decimal_places=2)
    ia12 = models.DecimalField(db_column='IA12', max_digits=18, decimal_places=2)
    ia13 = models.DecimalField(db_column='IA13', max_digits=18, decimal_places=2)
    ia14 = models.DecimalField(db_column='IA14', max_digits=18, decimal_places=2)
    ia15 = models.DecimalField(db_column='IA15', max_digits=18, decimal_places=2)

    appstatus = models.CharField(db_column='Appstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')
    createdby = models.CharField(db_column='Createdby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Ent_Increment'

    # ✅ Read-only properties (won’t be written to DB, but you can still use them in templates/views)
    @property
    def otot(self):
        return (self.oa01 or 0) + (self.oa02 or 0) + (self.oa03 or 0) + (self.oa04 or 0) + (self.oa05 or 0) + \
               (self.oa12 or 0) + (self.oa13 or 0) + (self.oa14 or 0) + (self.oa15 or 0)

    @property
    def itot(self):
        return (self.ia01 or 0) + (self.ia02 or 0) + (self.ia03 or 0) + (self.ia04 or 0) + (self.ia05 or 0) + \
               (self.ia12 or 0) + (self.ia13 or 0) + (self.ia14 or 0) + (self.ia15 or 0)

    @property
    def rtot(self):
        return self.otot + self.itot
    # (((((((([OA01]+[OA02])+[OA03])+[OA04])+[OA05])+[OA12])+[OA13])+[OA14])+[OA15])
    # (((((((([IA01]+[IA02])+[IA03])+[IA04])+[IA05])+[IA12])+[IA13])+[IA14])+[IA15])
    
class EntLeavechange(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    attnid = models.IntegerField(db_column='AttnID')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    attndt = models.DateTimeField(db_column='Attndt')  # Field name made lowercase.
    ofnshift = models.DecimalField(db_column='OFNshift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oanshift = models.DecimalField(db_column='OANshift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oregot = models.DecimalField(db_column='ORegOT', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ofnlcode = models.CharField(db_column='OFNLcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    oanlcode = models.CharField(db_column='OANLcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    nfnlcode = models.CharField(db_column='NFNLcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    nanlcode = models.CharField(db_column='NANLcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Leavechange'


class EntLoanappl(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    loanreqdt = models.DateTimeField(db_column='Loanreqdt')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    loanamt = models.DecimalField(db_column='Loanamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    topupcount = models.IntegerField(db_column='Topupcount')  # Field name made lowercase.
    topupamt = models.IntegerField(db_column='Topupamt')  # Field name made lowercase.
    noofdues = models.IntegerField(db_column='Noofdues')  # Field name made lowercase.
    loanemi = models.DecimalField(db_column='Loanemi', max_digits=18, decimal_places=2)  # Field name made lowercase.
    dedmode = models.CharField(db_column='Dedmode', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    loanmethod = models.CharField(db_column='Loanmethod', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    dedstartfrom = models.DateTimeField(db_column='Dedstartfrom')  # Field name made lowercase.
    lnameid = models.IntegerField(db_column='LnameID', blank=True, null=True)  # Field name made lowercase.
    remarks = models.CharField(db_column='Remarks', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    sanctionamt = models.DecimalField(db_column='Sanctionamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    sanctionemi = models.DecimalField(db_column='Sanctionemi', max_digits=18, decimal_places=2)  # Field name made lowercase.
    sanctiondues = models.IntegerField(db_column='Sanctiondues')  # Field name made lowercase.
    intrate = models.DecimalField(db_column='Intrate', max_digits=18, decimal_places=2)  # Field name made lowercase.
    intamt = models.DecimalField(db_column='Intamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    sanctionnetamt = models.DecimalField(db_column='Sanctionnetamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    appstatus = models.CharField(db_column='Appstatus', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Loanappl'


class EntLoanmas(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    appid = models.IntegerField(db_column='AppID')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    loanno = models.CharField(db_column='Loanno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    loandt = models.CharField(db_column='Loandt', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    lnameid = models.IntegerField(db_column='LnameID')  # Field name made lowercase.
    loanamt = models.DecimalField(db_column='Loanamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    intrate = models.DecimalField(db_column='Intrate', max_digits=18, decimal_places=2)  # Field name made lowercase.
    loantenure = models.IntegerField(db_column='Loantenure')  # Field name made lowercase.
    loanemi = models.DecimalField(db_column='LoanEMI', max_digits=18, decimal_places=2)  # Field name made lowercase.
    intamt = models.DecimalField(db_column='Intamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    totalamt = models.DecimalField(db_column='Totalamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    dedby = models.CharField(db_column='Dedby', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    recstarton = models.DateTimeField(db_column='Recstarton')  # Field name made lowercase.
    recendon = models.DateTimeField(db_column='Recendon')  # Field name made lowercase.
    recdamt = models.DecimalField(db_column='Recdamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    foreclosureamt = models.DecimalField(db_column='Foreclosureamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    completedon = models.DateField(db_column='Completedon', blank=True, null=True)  # Field name made lowercase.
    badamt = models.DecimalField(db_column='Badamt', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    balamt = models.DecimalField(db_column='Balamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    remarks = models.TextField(db_column='Remarks', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    noofdues = models.DecimalField(db_column='Noofdues', max_digits=18, decimal_places=2)  # Field name made lowercase.
    paid = models.IntegerField(db_column='Paid')  # Field name made lowercase.
    unpaid = models.IntegerField(db_column='Unpaid')  # Field name made lowercase.
    
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Loanmas'

        
class EntLoanschedule(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    loanid = models.IntegerField(db_column='LoanID')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    deddt = models.DateField(db_column='Deddt')  # Field name made lowercase.
    dedmode = models.CharField(db_column='Dedmode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    dueamt = models.DecimalField(db_column='Dueamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    rded = models.DecimalField(db_column='Rded', max_digits=18, decimal_places=2)  # Field name made lowercase.
    cash1 = models.DecimalField(db_column='Cash1', max_digits=18, decimal_places=2)  # Field name made lowercase.
    cash2 = models.DecimalField(db_column='Cash2', max_digits=18, decimal_places=2)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Loanschedule'

class EntMatimecard(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    mstart = models.DateTimeField(db_column='Mstart', blank=True, null=True)  # Field name made lowercase.
    mend = models.DateTimeField(db_column='Mend', blank=True, null=True)  # Field name made lowercase.
    d01in = models.DateTimeField(db_column='D01In', blank=True, null=True)  # Field name made lowercase.
    d01out = models.DateTimeField(db_column='D01Out', blank=True, null=True)  # Field name made lowercase.
    d01shift = models.DecimalField(db_column='D01Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d01ot = models.IntegerField(db_column='D01OT')  # Field name made lowercase.
    d01attn = models.CharField(db_column='D01Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d02in = models.DateTimeField(db_column='D02In', blank=True, null=True)  # Field name made lowercase.
    d02out = models.DateTimeField(db_column='D02Out', blank=True, null=True)  # Field name made lowercase.
    d02shift = models.DecimalField(db_column='D02Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d02ot = models.IntegerField(db_column='D02OT')  # Field name made lowercase.
    d02attn = models.CharField(db_column='D02Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d03in = models.DateTimeField(db_column='D03In', blank=True, null=True)  # Field name made lowercase.
    d03out = models.DateTimeField(db_column='D03Out', blank=True, null=True)  # Field name made lowercase.
    d03shift = models.DecimalField(db_column='D03Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d03ot = models.IntegerField(db_column='D03OT')  # Field name made lowercase.
    d03attn = models.CharField(db_column='D03Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d04in = models.DateTimeField(db_column='D04In', blank=True, null=True)  # Field name made lowercase.
    d04out = models.DateTimeField(db_column='D04Out', blank=True, null=True)  # Field name made lowercase.
    d04shift = models.DecimalField(db_column='D04Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d04ot = models.IntegerField(db_column='D04OT')  # Field name made lowercase.
    d04attn = models.CharField(db_column='D04Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d05in = models.DateTimeField(db_column='D05In', blank=True, null=True)  # Field name made lowercase.
    d05out = models.DateTimeField(db_column='D05Out', blank=True, null=True)  # Field name made lowercase.
    d05shift = models.DecimalField(db_column='D05Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d05ot = models.IntegerField(db_column='D05OT')  # Field name made lowercase.
    d05attn = models.CharField(db_column='D05Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d06in = models.DateTimeField(db_column='D06In', blank=True, null=True)  # Field name made lowercase.
    d06out = models.DateTimeField(db_column='D06Out', blank=True, null=True)  # Field name made lowercase.
    d06shift = models.DecimalField(db_column='D06Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d06ot = models.IntegerField(db_column='D06OT')  # Field name made lowercase.
    d06attn = models.CharField(db_column='D06Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d07in = models.DateTimeField(db_column='D07In', blank=True, null=True)  # Field name made lowercase.
    d07out = models.DateTimeField(db_column='D07Out', blank=True, null=True)  # Field name made lowercase.
    d07shift = models.DecimalField(db_column='D07Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d07ot = models.IntegerField(db_column='D07OT')  # Field name made lowercase.
    d07attn = models.CharField(db_column='D07Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d08in = models.DateTimeField(db_column='D08In', blank=True, null=True)  # Field name made lowercase.
    d08out = models.DateTimeField(db_column='D08Out', blank=True, null=True)  # Field name made lowercase.
    d08shift = models.DecimalField(db_column='D08Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d08ot = models.IntegerField(db_column='D08OT')  # Field name made lowercase.
    d08attn = models.CharField(db_column='D08Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d09in = models.DateTimeField(db_column='D09In', blank=True, null=True)  # Field name made lowercase.
    d09out = models.DateTimeField(db_column='D09Out', blank=True, null=True)  # Field name made lowercase.
    d09shift = models.DecimalField(db_column='D09Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d09ot = models.IntegerField(db_column='D09OT')  # Field name made lowercase.
    d09attn = models.CharField(db_column='D09Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d10in = models.DateTimeField(db_column='D10In', blank=True, null=True)  # Field name made lowercase.
    d10out = models.DateTimeField(db_column='D10Out', blank=True, null=True)  # Field name made lowercase.
    d10shift = models.DecimalField(db_column='D10Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d10ot = models.IntegerField(db_column='D10OT')  # Field name made lowercase.
    d10attn = models.CharField(db_column='D10Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d11in = models.DateTimeField(db_column='D11In', blank=True, null=True)  # Field name made lowercase.
    d11out = models.DateTimeField(db_column='D11Out', blank=True, null=True)  # Field name made lowercase.
    d11shift = models.DecimalField(db_column='D11Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d11ot = models.IntegerField(db_column='D11OT')  # Field name made lowercase.
    d11attn = models.CharField(db_column='D11Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d12in = models.DateTimeField(db_column='D12In', blank=True, null=True)  # Field name made lowercase.
    d12out = models.DateTimeField(db_column='D12Out', blank=True, null=True)  # Field name made lowercase.
    d12shift = models.DecimalField(db_column='D12Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d12ot = models.IntegerField(db_column='D12OT')  # Field name made lowercase.
    d12attn = models.CharField(db_column='D12Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d13in = models.DateTimeField(db_column='D13In', blank=True, null=True)  # Field name made lowercase.
    d13out = models.DateTimeField(db_column='D13Out', blank=True, null=True)  # Field name made lowercase.
    d13shift = models.DecimalField(db_column='D13Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d13ot = models.IntegerField(db_column='D13OT')  # Field name made lowercase.
    d13attn = models.CharField(db_column='D13Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d14in = models.DateTimeField(db_column='D14In', blank=True, null=True)  # Field name made lowercase.
    d14out = models.DateTimeField(db_column='D14Out', blank=True, null=True)  # Field name made lowercase.
    d14shift = models.DecimalField(db_column='D14Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d14ot = models.IntegerField(db_column='D14OT')  # Field name made lowercase.
    d14attn = models.CharField(db_column='D14Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d15in = models.DateTimeField(db_column='D15In', blank=True, null=True)  # Field name made lowercase.
    d15out = models.DateTimeField(db_column='D15Out', blank=True, null=True)  # Field name made lowercase.
    d15shift = models.DecimalField(db_column='D15Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d15ot = models.IntegerField(db_column='D15OT')  # Field name made lowercase.
    d15attn = models.CharField(db_column='D15Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d16in = models.DateTimeField(db_column='D16In', blank=True, null=True)  # Field name made lowercase.
    d16out = models.DateTimeField(db_column='D16Out', blank=True, null=True)  # Field name made lowercase.
    d16shift = models.DecimalField(db_column='D16Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d16ot = models.IntegerField(db_column='D16OT')  # Field name made lowercase.
    d16attn = models.CharField(db_column='D16Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d17in = models.DateTimeField(db_column='D17In', blank=True, null=True)  # Field name made lowercase.
    d17out = models.DateTimeField(db_column='D17Out', blank=True, null=True)  # Field name made lowercase.
    d17shift = models.DecimalField(db_column='D17Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d17ot = models.IntegerField(db_column='D17OT')  # Field name made lowercase.
    d17attn = models.CharField(db_column='D17Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d18in = models.DateTimeField(db_column='D18In', blank=True, null=True)  # Field name made lowercase.
    d18out = models.DateTimeField(db_column='D18Out', blank=True, null=True)  # Field name made lowercase.
    d18shift = models.DecimalField(db_column='D18Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d18ot = models.IntegerField(db_column='D18OT')  # Field name made lowercase.
    d18attn = models.CharField(db_column='D18Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d19in = models.DateTimeField(db_column='D19In', blank=True, null=True)  # Field name made lowercase.
    d19out = models.DateTimeField(db_column='D19Out', blank=True, null=True)  # Field name made lowercase.
    d19shift = models.DecimalField(db_column='D19Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d19ot = models.IntegerField(db_column='D19OT')  # Field name made lowercase.
    d19attn = models.CharField(db_column='D19Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d20in = models.DateTimeField(db_column='D20In', blank=True, null=True)  # Field name made lowercase.
    d20out = models.DateTimeField(db_column='D20Out', blank=True, null=True)  # Field name made lowercase.
    d20shift = models.DecimalField(db_column='D20Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d20ot = models.IntegerField(db_column='D20OT')  # Field name made lowercase.
    d20attn = models.CharField(db_column='D20Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d21in = models.DateTimeField(db_column='D21In', blank=True, null=True)  # Field name made lowercase.
    d21out = models.DateTimeField(db_column='D21Out', blank=True, null=True)  # Field name made lowercase.
    d21shift = models.DecimalField(db_column='D21Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d21ot = models.IntegerField(db_column='D21OT')  # Field name made lowercase.
    d21attn = models.CharField(db_column='D21Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d22in = models.DateTimeField(db_column='D22In', blank=True, null=True)  # Field name made lowercase.
    d22out = models.DateTimeField(db_column='D22Out', blank=True, null=True)  # Field name made lowercase.
    d22shift = models.DecimalField(db_column='D22Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d22ot = models.IntegerField(db_column='D22OT')  # Field name made lowercase.
    d22attn = models.CharField(db_column='D22Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d23in = models.DateTimeField(db_column='D23In', blank=True, null=True)  # Field name made lowercase.
    d23out = models.DateTimeField(db_column='D23Out', blank=True, null=True)  # Field name made lowercase.
    d23shift = models.DecimalField(db_column='D23Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d23ot = models.IntegerField(db_column='D23OT')  # Field name made lowercase.
    d23attn = models.CharField(db_column='D23Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d24in = models.DateTimeField(db_column='D24In', blank=True, null=True)  # Field name made lowercase.
    d24out = models.DateTimeField(db_column='D24Out', blank=True, null=True)  # Field name made lowercase.
    d24shift = models.DecimalField(db_column='D24Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d24ot = models.IntegerField(db_column='D24OT')  # Field name made lowercase.
    d24attn = models.CharField(db_column='D24Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d25in = models.DateTimeField(db_column='D25In', blank=True, null=True)  # Field name made lowercase.
    d25out = models.DateTimeField(db_column='D25Out', blank=True, null=True)  # Field name made lowercase.
    d25shift = models.DecimalField(db_column='D25Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d25ot = models.IntegerField(db_column='D25OT')  # Field name made lowercase.
    d25attn = models.CharField(db_column='D25Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d26in = models.DateTimeField(db_column='D26In', blank=True, null=True)  # Field name made lowercase.
    d26out = models.DateTimeField(db_column='D26Out', blank=True, null=True)  # Field name made lowercase.
    d26shift = models.DecimalField(db_column='D26Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d26ot = models.IntegerField(db_column='D26OT')  # Field name made lowercase.
    d26attn = models.CharField(db_column='D26Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d27in = models.DateTimeField(db_column='D27In', blank=True, null=True)  # Field name made lowercase.
    d27out = models.DateTimeField(db_column='D27Out', blank=True, null=True)  # Field name made lowercase.
    d27shift = models.DecimalField(db_column='D27Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d27ot = models.IntegerField(db_column='D27OT')  # Field name made lowercase.
    d27attn = models.CharField(db_column='D27Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d28in = models.DateTimeField(db_column='D28In', blank=True, null=True)  # Field name made lowercase.
    d28out = models.DateTimeField(db_column='D28Out', blank=True, null=True)  # Field name made lowercase.
    d28shift = models.DecimalField(db_column='D28Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d28ot = models.IntegerField(db_column='D28OT')  # Field name made lowercase.
    d28attn = models.CharField(db_column='D28Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d29in = models.DateTimeField(db_column='D29In', blank=True, null=True)  # Field name made lowercase.
    d29out = models.DateTimeField(db_column='D29Out', blank=True, null=True)  # Field name made lowercase.
    d29shift = models.DecimalField(db_column='D29Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d29ot = models.IntegerField(db_column='D29OT')  # Field name made lowercase.
    d29attn = models.CharField(db_column='D29Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d30in = models.DateTimeField(db_column='D30In', blank=True, null=True)  # Field name made lowercase.
    d30out = models.DateTimeField(db_column='D30Out', blank=True, null=True)  # Field name made lowercase.
    d30shift = models.DecimalField(db_column='D30Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d30ot = models.IntegerField(db_column='D30OT')  # Field name made lowercase.
    d30attn = models.CharField(db_column='D30Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d31in = models.DateTimeField(db_column='D31In', blank=True, null=True)  # Field name made lowercase.
    d31out = models.DateTimeField(db_column='D31Out', blank=True, null=True)  # Field name made lowercase.
    d31shift = models.DecimalField(db_column='D31Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d31ot = models.IntegerField(db_column='D31OT')  # Field name made lowercase.
    d31attn = models.CharField(db_column='D31Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    prdays = models.DecimalField(db_column='PRdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    payot = models.IntegerField(db_column='PayOT')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Matimecard'


class EntMbsalary(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    smonthid = models.IntegerField(db_column='SmonthID')  # Field name made lowercase.
    mstart = models.DateField(db_column='Mstart')  # Field name made lowercase.
    mend = models.DateField(db_column='Mend')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    shiftwage = models.DecimalField(db_column='Shiftwage', max_digits=18, decimal_places=2)  # Field name made lowercase.
    diffot = models.DecimalField(db_column='Diffot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    diffotamt = models.DecimalField(db_column='Diffotamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    releasestatus = models.CharField(db_column='Releasestatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    paidstatus = models.BooleanField(db_column='Paidstatus')  # Field name made lowercase.
    paiddetails = models.CharField(db_column='Paiddetails', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Mbsalary'


class EntMbtimecard(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    mstart = models.DateTimeField(db_column='Mstart', blank=True, null=True)  # Field name made lowercase.
    mend = models.DateTimeField(db_column='Mend', blank=True, null=True)  # Field name made lowercase.
    d01in = models.DateTimeField(db_column='D01In', blank=True, null=True)  # Field name made lowercase.
    d01out = models.DateTimeField(db_column='D01Out', blank=True, null=True)  # Field name made lowercase.
    d01shift = models.DecimalField(db_column='D01Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d01ot = models.IntegerField(db_column='D01OT')  # Field name made lowercase.
    d01attn = models.CharField(db_column='D01Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d02in = models.DateTimeField(db_column='D02In', blank=True, null=True)  # Field name made lowercase.
    d02out = models.DateTimeField(db_column='D02Out', blank=True, null=True)  # Field name made lowercase.
    d02shift = models.DecimalField(db_column='D02Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d02ot = models.IntegerField(db_column='D02OT')  # Field name made lowercase.
    d02attn = models.CharField(db_column='D02Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d03in = models.DateTimeField(db_column='D03In', blank=True, null=True)  # Field name made lowercase.
    d03out = models.DateTimeField(db_column='D03Out', blank=True, null=True)  # Field name made lowercase.
    d03shift = models.DecimalField(db_column='D03Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d03ot = models.IntegerField(db_column='D03OT')  # Field name made lowercase.
    d03attn = models.CharField(db_column='D03Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d04in = models.DateTimeField(db_column='D04In', blank=True, null=True)  # Field name made lowercase.
    d04out = models.DateTimeField(db_column='D04Out', blank=True, null=True)  # Field name made lowercase.
    d04shift = models.DecimalField(db_column='D04Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d04ot = models.IntegerField(db_column='D04OT')  # Field name made lowercase.
    d04attn = models.CharField(db_column='D04Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d05in = models.DateTimeField(db_column='D05In', blank=True, null=True)  # Field name made lowercase.
    d05out = models.DateTimeField(db_column='D05Out', blank=True, null=True)  # Field name made lowercase.
    d05shift = models.DecimalField(db_column='D05Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d05ot = models.IntegerField(db_column='D05OT')  # Field name made lowercase.
    d05attn = models.CharField(db_column='D05Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d06in = models.DateTimeField(db_column='D06In', blank=True, null=True)  # Field name made lowercase.
    d06out = models.DateTimeField(db_column='D06Out', blank=True, null=True)  # Field name made lowercase.
    d06shift = models.DecimalField(db_column='D06Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d06ot = models.IntegerField(db_column='D06OT')  # Field name made lowercase.
    d06attn = models.CharField(db_column='D06Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d07in = models.DateTimeField(db_column='D07In', blank=True, null=True)  # Field name made lowercase.
    d07out = models.DateTimeField(db_column='D07Out', blank=True, null=True)  # Field name made lowercase.
    d07shift = models.DecimalField(db_column='D07Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d07ot = models.IntegerField(db_column='D07OT')  # Field name made lowercase.
    d07attn = models.CharField(db_column='D07Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d08in = models.DateTimeField(db_column='D08In', blank=True, null=True)  # Field name made lowercase.
    d08out = models.DateTimeField(db_column='D08Out', blank=True, null=True)  # Field name made lowercase.
    d08shift = models.DecimalField(db_column='D08Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d08ot = models.IntegerField(db_column='D08OT')  # Field name made lowercase.
    d08attn = models.CharField(db_column='D08Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d09in = models.DateTimeField(db_column='D09In', blank=True, null=True)  # Field name made lowercase.
    d09out = models.DateTimeField(db_column='D09Out', blank=True, null=True)  # Field name made lowercase.
    d09shift = models.DecimalField(db_column='D09Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d09ot = models.IntegerField(db_column='D09OT')  # Field name made lowercase.
    d09attn = models.CharField(db_column='D09Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d10in = models.DateTimeField(db_column='D10In', blank=True, null=True)  # Field name made lowercase.
    d10out = models.DateTimeField(db_column='D10Out', blank=True, null=True)  # Field name made lowercase.
    d10shift = models.DecimalField(db_column='D10Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d10ot = models.IntegerField(db_column='D10OT')  # Field name made lowercase.
    d10attn = models.CharField(db_column='D10Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d11in = models.DateTimeField(db_column='D11In', blank=True, null=True)  # Field name made lowercase.
    d11out = models.DateTimeField(db_column='D11Out', blank=True, null=True)  # Field name made lowercase.
    d11shift = models.DecimalField(db_column='D11Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d11ot = models.IntegerField(db_column='D11OT')  # Field name made lowercase.
    d11attn = models.CharField(db_column='D11Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d12in = models.DateTimeField(db_column='D12In', blank=True, null=True)  # Field name made lowercase.
    d12out = models.DateTimeField(db_column='D12Out', blank=True, null=True)  # Field name made lowercase.
    d12shift = models.DecimalField(db_column='D12Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d12ot = models.IntegerField(db_column='D12OT')  # Field name made lowercase.
    d12attn = models.CharField(db_column='D12Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d13in = models.DateTimeField(db_column='D13In', blank=True, null=True)  # Field name made lowercase.
    d13out = models.DateTimeField(db_column='D13Out', blank=True, null=True)  # Field name made lowercase.
    d13shift = models.DecimalField(db_column='D13Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d13ot = models.IntegerField(db_column='D13OT')  # Field name made lowercase.
    d13attn = models.CharField(db_column='D13Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d14in = models.DateTimeField(db_column='D14In', blank=True, null=True)  # Field name made lowercase.
    d14out = models.DateTimeField(db_column='D14Out', blank=True, null=True)  # Field name made lowercase.
    d14shift = models.DecimalField(db_column='D14Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d14ot = models.IntegerField(db_column='D14OT')  # Field name made lowercase.
    d14attn = models.CharField(db_column='D14Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d15in = models.DateTimeField(db_column='D15In', blank=True, null=True)  # Field name made lowercase.
    d15out = models.DateTimeField(db_column='D15Out', blank=True, null=True)  # Field name made lowercase.
    d15shift = models.DecimalField(db_column='D15Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d15ot = models.IntegerField(db_column='D15OT')  # Field name made lowercase.
    d15attn = models.CharField(db_column='D15Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d16in = models.DateTimeField(db_column='D16In', blank=True, null=True)  # Field name made lowercase.
    d16out = models.DateTimeField(db_column='D16Out', blank=True, null=True)  # Field name made lowercase.
    d16shift = models.DecimalField(db_column='D16Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d16ot = models.IntegerField(db_column='D16OT')  # Field name made lowercase.
    d16attn = models.CharField(db_column='D16Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d17in = models.DateTimeField(db_column='D17In', blank=True, null=True)  # Field name made lowercase.
    d17out = models.DateTimeField(db_column='D17Out', blank=True, null=True)  # Field name made lowercase.
    d17shift = models.DecimalField(db_column='D17Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d17ot = models.IntegerField(db_column='D17OT')  # Field name made lowercase.
    d17attn = models.CharField(db_column='D17Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d18in = models.DateTimeField(db_column='D18In', blank=True, null=True)  # Field name made lowercase.
    d18out = models.DateTimeField(db_column='D18Out', blank=True, null=True)  # Field name made lowercase.
    d18shift = models.DecimalField(db_column='D18Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d18ot = models.IntegerField(db_column='D18OT')  # Field name made lowercase.
    d18attn = models.CharField(db_column='D18Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d19in = models.DateTimeField(db_column='D19In', blank=True, null=True)  # Field name made lowercase.
    d19out = models.DateTimeField(db_column='D19Out', blank=True, null=True)  # Field name made lowercase.
    d19shift = models.DecimalField(db_column='D19Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d19ot = models.IntegerField(db_column='D19OT')  # Field name made lowercase.
    d19attn = models.CharField(db_column='D19Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d20in = models.DateTimeField(db_column='D20In', blank=True, null=True)  # Field name made lowercase.
    d20out = models.DateTimeField(db_column='D20Out', blank=True, null=True)  # Field name made lowercase.
    d20shift = models.DecimalField(db_column='D20Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d20ot = models.IntegerField(db_column='D20OT')  # Field name made lowercase.
    d20attn = models.CharField(db_column='D20Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d21in = models.DateTimeField(db_column='D21In', blank=True, null=True)  # Field name made lowercase.
    d21out = models.DateTimeField(db_column='D21Out', blank=True, null=True)  # Field name made lowercase.
    d21shift = models.DecimalField(db_column='D21Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d21ot = models.IntegerField(db_column='D21OT')  # Field name made lowercase.
    d21attn = models.CharField(db_column='D21Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d22in = models.DateTimeField(db_column='D22In', blank=True, null=True)  # Field name made lowercase.
    d22out = models.DateTimeField(db_column='D22Out', blank=True, null=True)  # Field name made lowercase.
    d22shift = models.DecimalField(db_column='D22Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d22ot = models.IntegerField(db_column='D22OT')  # Field name made lowercase.
    d22attn = models.CharField(db_column='D22Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d23in = models.DateTimeField(db_column='D23In', blank=True, null=True)  # Field name made lowercase.
    d23out = models.DateTimeField(db_column='D23Out', blank=True, null=True)  # Field name made lowercase.
    d23shift = models.DecimalField(db_column='D23Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d23ot = models.IntegerField(db_column='D23OT')  # Field name made lowercase.
    d23attn = models.CharField(db_column='D23Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d24in = models.DateTimeField(db_column='D24In', blank=True, null=True)  # Field name made lowercase.
    d24out = models.DateTimeField(db_column='D24Out', blank=True, null=True)  # Field name made lowercase.
    d24shift = models.DecimalField(db_column='D24Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d24ot = models.IntegerField(db_column='D24OT')  # Field name made lowercase.
    d24attn = models.CharField(db_column='D24Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d25in = models.DateTimeField(db_column='D25In', blank=True, null=True)  # Field name made lowercase.
    d25out = models.DateTimeField(db_column='D25Out', blank=True, null=True)  # Field name made lowercase.
    d25shift = models.DecimalField(db_column='D25Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d25ot = models.IntegerField(db_column='D25OT')  # Field name made lowercase.
    d25attn = models.CharField(db_column='D25Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d26in = models.DateTimeField(db_column='D26In', blank=True, null=True)  # Field name made lowercase.
    d26out = models.DateTimeField(db_column='D26Out', blank=True, null=True)  # Field name made lowercase.
    d26shift = models.DecimalField(db_column='D26Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d26ot = models.IntegerField(db_column='D26OT')  # Field name made lowercase.
    d26attn = models.CharField(db_column='D26Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d27in = models.DateTimeField(db_column='D27In', blank=True, null=True)  # Field name made lowercase.
    d27out = models.DateTimeField(db_column='D27Out', blank=True, null=True)  # Field name made lowercase.
    d27shift = models.DecimalField(db_column='D27Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d27ot = models.IntegerField(db_column='D27OT')  # Field name made lowercase.
    d27attn = models.CharField(db_column='D27Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d28in = models.DateTimeField(db_column='D28In', blank=True, null=True)  # Field name made lowercase.
    d28out = models.DateTimeField(db_column='D28Out', blank=True, null=True)  # Field name made lowercase.
    d28shift = models.DecimalField(db_column='D28Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d28ot = models.IntegerField(db_column='D28OT')  # Field name made lowercase.
    d28attn = models.CharField(db_column='D28Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d29in = models.DateTimeField(db_column='D29In', blank=True, null=True)  # Field name made lowercase.
    d29out = models.DateTimeField(db_column='D29Out', blank=True, null=True)  # Field name made lowercase.
    d29shift = models.DecimalField(db_column='D29Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d29ot = models.IntegerField(db_column='D29OT')  # Field name made lowercase.
    d29attn = models.CharField(db_column='D29Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d30in = models.DateTimeField(db_column='D30In', blank=True, null=True)  # Field name made lowercase.
    d30out = models.DateTimeField(db_column='D30Out', blank=True, null=True)  # Field name made lowercase.
    d30shift = models.DecimalField(db_column='D30Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d30ot = models.IntegerField(db_column='D30OT')  # Field name made lowercase.
    d30attn = models.CharField(db_column='D30Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d31in = models.DateTimeField(db_column='D31In', blank=True, null=True)  # Field name made lowercase.
    d31out = models.DateTimeField(db_column='D31Out', blank=True, null=True)  # Field name made lowercase.
    d31shift = models.DecimalField(db_column='D31Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d31ot = models.IntegerField(db_column='D31OT')  # Field name made lowercase.
    d31attn = models.CharField(db_column='D31Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    prdays = models.DecimalField(db_column='PRdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    payot = models.IntegerField(db_column='PayOT')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Mbtimecard'


class EntMearning(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    msalaryid = models.IntegerField(db_column='MsalaryID', blank=True, null=True)  # Field name made lowercase.
    smonthid = models.IntegerField(db_column='SmonthID')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    salcode = models.CharField(db_column='Salcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    salamt = models.DecimalField(db_column='Salamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    earnamt = models.DecimalField(db_column='Earnamt', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Mearning'


class EntMleave(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    smonthid = models.IntegerField(db_column='SmonthID', blank=True, null=True)  # Field name made lowercase.
    smonth = models.DateTimeField(db_column='Smonth', blank=True, null=True)  # Field name made lowercase.
    mstart = models.DateTimeField(db_column='Mstart', blank=True, null=True)  # Field name made lowercase.
    mend = models.DateTimeField(db_column='Mend', blank=True, null=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID', blank=True, null=True)  # Field name made lowercase.
    clop = models.DecimalField(db_column='CLop', max_digits=18, decimal_places=2)  # Field name made lowercase.
    clcr = models.DecimalField(db_column='CLcr', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    clutil = models.DecimalField(db_column='CLutil', max_digits=18, decimal_places=2)  # Field name made lowercase.
    clbal = models.DecimalField(db_column='CLbal', max_digits=20, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    elop = models.DecimalField(db_column='ELop', max_digits=18, decimal_places=2)  # Field name made lowercase.
    elcr = models.DecimalField(db_column='ELcr', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    elutil = models.DecimalField(db_column='ELutil', max_digits=18, decimal_places=0)  # Field name made lowercase.
    elbal = models.DecimalField(db_column='ELbal', max_digits=21, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    mlop = models.DecimalField(db_column='MLop', max_digits=18, decimal_places=2)  # Field name made lowercase.
    mlcr = models.DecimalField(db_column='MLcr', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    mlutil = models.DecimalField(db_column='MLutil', max_digits=18, decimal_places=2)  # Field name made lowercase.
    mlbal = models.DecimalField(db_column='MLbal', max_digits=20, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    slop = models.DecimalField(db_column='SLop', max_digits=18, decimal_places=2)  # Field name made lowercase.
    slcr = models.DecimalField(db_column='SLcr', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    slutil = models.DecimalField(db_column='SLutil', max_digits=18, decimal_places=2)  # Field name made lowercase.
    slbal = models.DecimalField(db_column='SLbal', max_digits=20, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    chop = models.DecimalField(db_column='CHop', max_digits=18, decimal_places=2)  # Field name made lowercase.
    chcr = models.DecimalField(db_column='CHcr', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    chutil = models.DecimalField(db_column='CHutil', max_digits=18, decimal_places=2)  # Field name made lowercase.
    chbal = models.DecimalField(db_column='CHbal', max_digits=20, decimal_places=2, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Mleave'


class EntMsalary(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    smonthid = models.IntegerField(db_column='SmonthID')  # Field name made lowercase.
    mstart = models.DateTimeField(db_column='Mstart')  # Field name made lowercase.
    mend = models.DateTimeField(db_column='Mend')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    a01 = models.DecimalField(db_column='A01', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a02 = models.DecimalField(db_column='A02', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a03 = models.DecimalField(db_column='A03', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a04 = models.DecimalField(db_column='A04', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a05 = models.DecimalField(db_column='A05', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a06 = models.DecimalField(db_column='A06', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a07 = models.DecimalField(db_column='A07', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a08 = models.DecimalField(db_column='A08', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a09 = models.DecimalField(db_column='A09', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a10 = models.DecimalField(db_column='A10', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a11 = models.DecimalField(db_column='A11', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a12 = models.DecimalField(db_column='A12', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a13 = models.DecimalField(db_column='A13', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a14 = models.DecimalField(db_column='A14', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a15 = models.DecimalField(db_column='A15', max_digits=18, decimal_places=2)  # Field name made lowercase.
    atot = models.DecimalField(db_column='Atot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e01 = models.DecimalField(db_column='E01', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e02 = models.DecimalField(db_column='E02', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e03 = models.DecimalField(db_column='E03', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e04 = models.DecimalField(db_column='E04', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e05 = models.DecimalField(db_column='E05', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e06 = models.DecimalField(db_column='E06', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e07 = models.DecimalField(db_column='E07', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e08 = models.DecimalField(db_column='E08', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e09 = models.DecimalField(db_column='E09', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e10 = models.DecimalField(db_column='E10', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e11 = models.DecimalField(db_column='E11', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e12 = models.DecimalField(db_column='E12', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e13 = models.DecimalField(db_column='E13', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e14 = models.DecimalField(db_column='E14', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e15 = models.DecimalField(db_column='E15', max_digits=18, decimal_places=2)  # Field name made lowercase.
    etot = models.DecimalField(db_column='Etot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wdays = models.DecimalField(db_column='Wdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    aldays = models.DecimalField(db_column='ALdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    fldays = models.DecimalField(db_column='FLdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wodays = models.DecimalField(db_column='WOdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wwodays = models.DecimalField(db_column='Wwodays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wfldays = models.DecimalField(db_column='Wfldays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oth = models.DecimalField(db_column='Oth', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wamt = models.DecimalField(db_column='Wamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    alamt = models.DecimalField(db_column='Alamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    flamt = models.DecimalField(db_column='Flamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    woamt = models.DecimalField(db_column='WOamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wwoamt = models.DecimalField(db_column='Wwoamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wflamt = models.DecimalField(db_column='Wflamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    othamt = models.DecimalField(db_column='Othamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    gramt = models.DecimalField(db_column='Gramt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d01 = models.DecimalField(db_column='D01', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d02 = models.DecimalField(db_column='D02', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d03 = models.DecimalField(db_column='D03', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d04 = models.DecimalField(db_column='D04', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d05 = models.DecimalField(db_column='D05', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d06 = models.DecimalField(db_column='D06', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d07 = models.DecimalField(db_column='D07', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d08 = models.DecimalField(db_column='D08', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d09 = models.DecimalField(db_column='D09', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d10 = models.DecimalField(db_column='D10', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d11 = models.DecimalField(db_column='D11', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d12 = models.DecimalField(db_column='D12', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d13 = models.DecimalField(db_column='D13', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d14 = models.DecimalField(db_column='D14', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d15 = models.DecimalField(db_column='D15', max_digits=18, decimal_places=2)  # Field name made lowercase.
    dtot = models.DecimalField(db_column='Dtot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ntot = models.DecimalField(db_column='Ntot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    pftot = models.DecimalField(db_column='Pftot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    pstot = models.DecimalField(db_column='Pstot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    esitot = models.DecimalField(db_column='Esitot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    erpf = models.DecimalField(db_column='Erpf', max_digits=18, decimal_places=2)  # Field name made lowercase.
    erps = models.DecimalField(db_column='Erps', max_digits=18, decimal_places=2)  # Field name made lowercase.
    eresi = models.DecimalField(db_column='ErEsi', max_digits=18, decimal_places=2)  # Field name made lowercase.
    totdays = models.DecimalField(db_column='Totdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    totwdays = models.DecimalField(db_column='Totwdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    lopdays = models.DecimalField(db_column='Lopdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    workdays = models.DecimalField(db_column='Workdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    erpftot = models.DecimalField(db_column='Erpftot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    pfstatus = models.BooleanField(db_column='PFstatus')  # Field name made lowercase.
    psstatus = models.BooleanField(db_column='PSstatus')  # Field name made lowercase.
    esistatus = models.BooleanField(db_column='ESIstatus')  # Field name made lowercase.
    vpf = models.DecimalField(db_column='Vpf', max_digits=18, decimal_places=2)  # Field name made lowercase.
    remarks = models.CharField(db_column='Remarks', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    approvalstatus = models.CharField(db_column='Approvalstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    releasestatus = models.CharField(db_column='Releasestatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    paystat = models.BooleanField(db_column='Paystat')  # Field name made lowercase.
    paydt = models.DateTimeField(db_column='Paydt', blank=True, null=True)  # Field name made lowercase.
    lopamt = models.DecimalField(db_column='Lopamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    busscode = models.CharField(db_column='Busscode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    deptid = models.IntegerField(db_column='DeptID', blank=True, null=True)  # Field name made lowercase.
    sdeptid = models.IntegerField(db_column='SDeptID', blank=True, null=True)  # Field name made lowercase.
    desigid = models.IntegerField(db_column='DesigID', blank=True, null=True)  # Field name made lowercase.
    catgid = models.IntegerField(db_column='CatgID', blank=True, null=True)  # Field name made lowercase.
    scatgid = models.IntegerField(db_column='SCatgID', blank=True, null=True)  # Field name made lowercase.
    secid = models.IntegerField(db_column='SecID', blank=True, null=True)  # Field name made lowercase.
    gradeid = models.IntegerField(db_column='GradeID', blank=True, null=True)  # Field name made lowercase.
    f11grpid = models.IntegerField(db_column='F11grpID', blank=True, null=True)  # Field name made lowercase.
    payid = models.IntegerField(db_column='PayID', blank=True, null=True)  # Field name made lowercase.
    bankid = models.IntegerField(db_column='BankID', blank=True, null=True)  # Field name made lowercase.
    bankcode = models.CharField(db_column='Bankcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    branchcode = models.CharField(db_column='Branchcode', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ifscode = models.CharField(db_column='IFScode', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bankacno = models.CharField(db_column='Bankacno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    curcode = models.CharField(db_column='Curcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    curvalue = models.DecimalField(db_column='Curvalue', max_digits=18, decimal_places=2)  # Field name made lowercase.
    fcuramt = models.DecimalField(db_column='Fcuramt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bnsopshift = models.DecimalField(db_column='Bnsopshift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bnsopamt = models.DecimalField(db_column='Bnsopamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bnsclshift = models.DecimalField(db_column='Bnsclshift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bnsclamt = models.DecimalField(db_column='Bnsclamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    amtinwords = models.TextField(db_column='Amtinwords', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    late = models.DecimalField(db_column='Late', max_digits=18, decimal_places=2)  # Field name made lowercase.
    issuedt = models.DateTimeField(db_column='Issuedt', blank=True, null=True)  # Field name made lowercase.
    utrno = models.BinaryField(db_column='UTRno', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Msalary'


class EntMtimecard(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    mstart = models.DateTimeField(db_column='Mstart')  # Field name made lowercase.
    mend = models.DateTimeField(db_column='Mend')  # Field name made lowercase.
    d01in = models.DateTimeField(db_column='D01In', blank=True, null=True)  # Field name made lowercase.
    d01out = models.DateTimeField(db_column='D01Out', blank=True, null=True)  # Field name made lowercase.
    d01shift = models.DecimalField(db_column='D01Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d01ot = models.IntegerField(db_column='D01OT')  # Field name made lowercase.
    d01attn = models.CharField(db_column='D01Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d01per = models.IntegerField(db_column='D01Per')  # Field name made lowercase.
    d02in = models.DateTimeField(db_column='D02In', blank=True, null=True)  # Field name made lowercase.
    d02out = models.DateTimeField(db_column='D02Out', blank=True, null=True)  # Field name made lowercase.
    d02shift = models.DecimalField(db_column='D02Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d02ot = models.IntegerField(db_column='D02OT')  # Field name made lowercase.
    d02attn = models.CharField(db_column='D02Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d02per = models.IntegerField(db_column='D02Per')  # Field name made lowercase.
    d03in = models.DateTimeField(db_column='D03In', blank=True, null=True)  # Field name made lowercase.
    d03out = models.DateTimeField(db_column='D03Out', blank=True, null=True)  # Field name made lowercase.
    d03shift = models.DecimalField(db_column='D03Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d03ot = models.IntegerField(db_column='D03OT')  # Field name made lowercase.
    d03attn = models.CharField(db_column='D03Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d03per = models.IntegerField(db_column='D03Per')  # Field name made lowercase.
    d04in = models.DateTimeField(db_column='D04In', blank=True, null=True)  # Field name made lowercase.
    d04out = models.DateTimeField(db_column='D04Out', blank=True, null=True)  # Field name made lowercase.
    d04shift = models.DecimalField(db_column='D04Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d04ot = models.IntegerField(db_column='D04OT')  # Field name made lowercase.
    d04attn = models.CharField(db_column='D04Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d04per = models.IntegerField(db_column='D04Per')  # Field name made lowercase.
    d05in = models.DateTimeField(db_column='D05In', blank=True, null=True)  # Field name made lowercase.
    d05out = models.DateTimeField(db_column='D05Out', blank=True, null=True)  # Field name made lowercase.
    d05shift = models.DecimalField(db_column='D05Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d05ot = models.IntegerField(db_column='D05OT')  # Field name made lowercase.
    d05attn = models.CharField(db_column='D05Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d05per = models.IntegerField(db_column='D05Per')  # Field name made lowercase.
    d06in = models.DateTimeField(db_column='D06In', blank=True, null=True)  # Field name made lowercase.
    d06out = models.DateTimeField(db_column='D06Out', blank=True, null=True)  # Field name made lowercase.
    d06shift = models.DecimalField(db_column='D06Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d06ot = models.IntegerField(db_column='D06OT')  # Field name made lowercase.
    d06attn = models.CharField(db_column='D06Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d06per = models.IntegerField(db_column='D06Per')  # Field name made lowercase.
    d07in = models.DateTimeField(db_column='D07In', blank=True, null=True)  # Field name made lowercase.
    d07out = models.DateTimeField(db_column='D07Out', blank=True, null=True)  # Field name made lowercase.
    d07shift = models.DecimalField(db_column='D07Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d07ot = models.IntegerField(db_column='D07OT')  # Field name made lowercase.
    d07attn = models.CharField(db_column='D07Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d07per = models.IntegerField(db_column='D07Per')  # Field name made lowercase.
    d08in = models.DateTimeField(db_column='D08In', blank=True, null=True)  # Field name made lowercase.
    d08out = models.DateTimeField(db_column='D08Out', blank=True, null=True)  # Field name made lowercase.
    d08shift = models.DecimalField(db_column='D08Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d08ot = models.IntegerField(db_column='D08OT')  # Field name made lowercase.
    d08attn = models.CharField(db_column='D08Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d08per = models.IntegerField(db_column='D08Per')  # Field name made lowercase.
    d09in = models.DateTimeField(db_column='D09In', blank=True, null=True)  # Field name made lowercase.
    d09out = models.DateTimeField(db_column='D09Out', blank=True, null=True)  # Field name made lowercase.
    d09shift = models.DecimalField(db_column='D09Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d09ot = models.IntegerField(db_column='D09OT')  # Field name made lowercase.
    d09attn = models.CharField(db_column='D09Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d09per = models.IntegerField(db_column='D09Per')  # Field name made lowercase.
    d10in = models.DateTimeField(db_column='D10In', blank=True, null=True)  # Field name made lowercase.
    d10out = models.DateTimeField(db_column='D10Out', blank=True, null=True)  # Field name made lowercase.
    d10shift = models.DecimalField(db_column='D10Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d10ot = models.IntegerField(db_column='D10OT')  # Field name made lowercase.
    d10attn = models.CharField(db_column='D10Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d10per = models.IntegerField(db_column='D10Per')  # Field name made lowercase.
    d11in = models.DateTimeField(db_column='D11In', blank=True, null=True)  # Field name made lowercase.
    d11out = models.DateTimeField(db_column='D11Out', blank=True, null=True)  # Field name made lowercase.
    d11shift = models.DecimalField(db_column='D11Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d11ot = models.IntegerField(db_column='D11OT')  # Field name made lowercase.
    d11attn = models.CharField(db_column='D11Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d11per = models.IntegerField(db_column='D11Per')  # Field name made lowercase.
    d12in = models.DateTimeField(db_column='D12In', blank=True, null=True)  # Field name made lowercase.
    d12out = models.DateTimeField(db_column='D12Out', blank=True, null=True)  # Field name made lowercase.
    d12shift = models.DecimalField(db_column='D12Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d12ot = models.IntegerField(db_column='D12OT')  # Field name made lowercase.
    d12attn = models.CharField(db_column='D12Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d12per = models.IntegerField(db_column='D12Per')  # Field name made lowercase.
    d13in = models.DateTimeField(db_column='D13In', blank=True, null=True)  # Field name made lowercase.
    d13out = models.DateTimeField(db_column='D13Out', blank=True, null=True)  # Field name made lowercase.
    d13shift = models.DecimalField(db_column='D13Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d13ot = models.IntegerField(db_column='D13OT')  # Field name made lowercase.
    d13attn = models.CharField(db_column='D13Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d13per = models.IntegerField(db_column='D13Per')  # Field name made lowercase.
    d14in = models.DateTimeField(db_column='D14In', blank=True, null=True)  # Field name made lowercase.
    d14out = models.DateTimeField(db_column='D14Out', blank=True, null=True)  # Field name made lowercase.
    d14shift = models.DecimalField(db_column='D14Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d14ot = models.IntegerField(db_column='D14OT')  # Field name made lowercase.
    d14attn = models.CharField(db_column='D14Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d14per = models.IntegerField(db_column='D14Per')  # Field name made lowercase.
    d15in = models.DateTimeField(db_column='D15In', blank=True, null=True)  # Field name made lowercase.
    d15out = models.DateTimeField(db_column='D15Out', blank=True, null=True)  # Field name made lowercase.
    d15shift = models.DecimalField(db_column='D15Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d15ot = models.IntegerField(db_column='D15OT')  # Field name made lowercase.
    d15attn = models.CharField(db_column='D15Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d15per = models.IntegerField(db_column='D15Per')  # Field name made lowercase.
    d16in = models.DateTimeField(db_column='D16In', blank=True, null=True)  # Field name made lowercase.
    d16out = models.DateTimeField(db_column='D16Out', blank=True, null=True)  # Field name made lowercase.
    d16shift = models.DecimalField(db_column='D16Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d16ot = models.IntegerField(db_column='D16OT')  # Field name made lowercase.
    d16attn = models.CharField(db_column='D16Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d16per = models.IntegerField(db_column='D16Per')  # Field name made lowercase.
    d17in = models.DateTimeField(db_column='D17In', blank=True, null=True)  # Field name made lowercase.
    d17out = models.DateTimeField(db_column='D17Out', blank=True, null=True)  # Field name made lowercase.
    d17shift = models.DecimalField(db_column='D17Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d17ot = models.IntegerField(db_column='D17OT')  # Field name made lowercase.
    d17attn = models.CharField(db_column='D17Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d17per = models.IntegerField(db_column='D17Per')  # Field name made lowercase.
    d18in = models.DateTimeField(db_column='D18In', blank=True, null=True)  # Field name made lowercase.
    d18out = models.DateTimeField(db_column='D18Out', blank=True, null=True)  # Field name made lowercase.
    d18shift = models.DecimalField(db_column='D18Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d18ot = models.IntegerField(db_column='D18OT')  # Field name made lowercase.
    d18attn = models.CharField(db_column='D18Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d18per = models.IntegerField(db_column='D18Per')  # Field name made lowercase.
    d19in = models.DateTimeField(db_column='D19In', blank=True, null=True)  # Field name made lowercase.
    d19out = models.DateTimeField(db_column='D19Out', blank=True, null=True)  # Field name made lowercase.
    d19shift = models.DecimalField(db_column='D19Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d19ot = models.IntegerField(db_column='D19OT')  # Field name made lowercase.
    d19attn = models.CharField(db_column='D19Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d19per = models.IntegerField(db_column='D19Per')  # Field name made lowercase.
    d20in = models.DateTimeField(db_column='D20In', blank=True, null=True)  # Field name made lowercase.
    d20out = models.DateTimeField(db_column='D20Out', blank=True, null=True)  # Field name made lowercase.
    d20shift = models.DecimalField(db_column='D20Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d20ot = models.IntegerField(db_column='D20OT')  # Field name made lowercase.
    d20attn = models.CharField(db_column='D20Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d20per = models.IntegerField(db_column='D20Per')  # Field name made lowercase.
    d21in = models.DateTimeField(db_column='D21In', blank=True, null=True)  # Field name made lowercase.
    d21out = models.DateTimeField(db_column='D21Out', blank=True, null=True)  # Field name made lowercase.
    d21shift = models.DecimalField(db_column='D21Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d21ot = models.IntegerField(db_column='D21OT')  # Field name made lowercase.
    d21attn = models.CharField(db_column='D21Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d21per = models.IntegerField(db_column='D21Per')  # Field name made lowercase.
    d22in = models.DateTimeField(db_column='D22In', blank=True, null=True)  # Field name made lowercase.
    d22out = models.DateTimeField(db_column='D22Out', blank=True, null=True)  # Field name made lowercase.
    d22shift = models.DecimalField(db_column='D22Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d22ot = models.IntegerField(db_column='D22OT')  # Field name made lowercase.
    d22attn = models.CharField(db_column='D22Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d22per = models.IntegerField(db_column='D22Per')  # Field name made lowercase.
    d23in = models.DateTimeField(db_column='D23In', blank=True, null=True)  # Field name made lowercase.
    d23out = models.DateTimeField(db_column='D23Out', blank=True, null=True)  # Field name made lowercase.
    d23shift = models.DecimalField(db_column='D23Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d23ot = models.IntegerField(db_column='D23OT')  # Field name made lowercase.
    d23attn = models.CharField(db_column='D23Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d23per = models.IntegerField(db_column='D23Per')  # Field name made lowercase.
    d24in = models.DateTimeField(db_column='D24In', blank=True, null=True)  # Field name made lowercase.
    d24out = models.DateTimeField(db_column='D24Out', blank=True, null=True)  # Field name made lowercase.
    d24shift = models.DecimalField(db_column='D24Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d24ot = models.IntegerField(db_column='D24OT')  # Field name made lowercase.
    d24attn = models.CharField(db_column='D24Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d24per = models.IntegerField(db_column='D24Per')  # Field name made lowercase.
    d25in = models.DateTimeField(db_column='D25In', blank=True, null=True)  # Field name made lowercase.
    d25out = models.DateTimeField(db_column='D25Out', blank=True, null=True)  # Field name made lowercase.
    d25shift = models.DecimalField(db_column='D25Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d25ot = models.IntegerField(db_column='D25OT')  # Field name made lowercase.
    d25attn = models.CharField(db_column='D25Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d25per = models.IntegerField(db_column='D25Per')  # Field name made lowercase.
    d26in = models.DateTimeField(db_column='D26In', blank=True, null=True)  # Field name made lowercase.
    d26out = models.DateTimeField(db_column='D26Out', blank=True, null=True)  # Field name made lowercase.
    d26shift = models.DecimalField(db_column='D26Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d26ot = models.IntegerField(db_column='D26OT')  # Field name made lowercase.
    d26attn = models.CharField(db_column='D26Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d26per = models.IntegerField(db_column='D26Per')  # Field name made lowercase.
    d27in = models.DateTimeField(db_column='D27In', blank=True, null=True)  # Field name made lowercase.
    d27out = models.DateTimeField(db_column='D27Out', blank=True, null=True)  # Field name made lowercase.
    d27shift = models.DecimalField(db_column='D27Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d27ot = models.IntegerField(db_column='D27OT')  # Field name made lowercase.
    d27attn = models.CharField(db_column='D27Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d27per = models.IntegerField(db_column='D27Per')  # Field name made lowercase.
    d28in = models.DateTimeField(db_column='D28In', blank=True, null=True)  # Field name made lowercase.
    d28out = models.DateTimeField(db_column='D28Out', blank=True, null=True)  # Field name made lowercase.
    d28shift = models.DecimalField(db_column='D28Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d28ot = models.IntegerField(db_column='D28OT')  # Field name made lowercase.
    d28attn = models.CharField(db_column='D28Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d28per = models.IntegerField(db_column='D28Per')  # Field name made lowercase.
    d29in = models.DateTimeField(db_column='D29In', blank=True, null=True)  # Field name made lowercase.
    d29out = models.DateTimeField(db_column='D29Out', blank=True, null=True)  # Field name made lowercase.
    d29shift = models.DecimalField(db_column='D29Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d29ot = models.IntegerField(db_column='D29OT')  # Field name made lowercase.
    d29attn = models.CharField(db_column='D29Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d29per = models.IntegerField(db_column='D29Per')  # Field name made lowercase.
    d30in = models.DateTimeField(db_column='D30In', blank=True, null=True)  # Field name made lowercase.
    d30out = models.DateTimeField(db_column='D30Out', blank=True, null=True)  # Field name made lowercase.
    d30shift = models.DecimalField(db_column='D30Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d30ot = models.IntegerField(db_column='D30OT')  # Field name made lowercase.
    d30attn = models.CharField(db_column='D30Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d30per = models.IntegerField(db_column='D30Per')  # Field name made lowercase.
    d31in = models.DateTimeField(db_column='D31In', blank=True, null=True)  # Field name made lowercase.
    d31out = models.DateTimeField(db_column='D31Out', blank=True, null=True)  # Field name made lowercase.
    d31shift = models.DecimalField(db_column='D31Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d31ot = models.IntegerField(db_column='D31OT')  # Field name made lowercase.
    d31attn = models.CharField(db_column='D31Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d31per = models.IntegerField(db_column='D31Per')  # Field name made lowercase.
    prdays = models.DecimalField(db_column='PRdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    payot = models.IntegerField(db_column='PayOT')  # Field name made lowercase.
    eldays = models.DecimalField(db_column='ELdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    nhdays = models.DecimalField(db_column='NHdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wodays = models.DecimalField(db_column='WOdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    cldays = models.DecimalField(db_column='CLdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    lopdays = models.DecimalField(db_column='LOPdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oddays = models.DecimalField(db_column='ODdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    codays = models.DecimalField(db_column='COdays', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Mtimecard'


class EntOtreg(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    mstart = models.DateTimeField(db_column='Mstart')  # Field name made lowercase.
    mend = models.DateTimeField(db_column='Mend')  # Field name made lowercase.
    d01ot = models.IntegerField(db_column='D01OT')  # Field name made lowercase.
    d02ot = models.IntegerField(db_column='D02OT')  # Field name made lowercase.
    d03ot = models.IntegerField(db_column='D03OT')  # Field name made lowercase.
    d04ot = models.IntegerField(db_column='D04OT')  # Field name made lowercase.
    d05ot = models.IntegerField(db_column='D05OT')  # Field name made lowercase.
    d06ot = models.IntegerField(db_column='D06OT')  # Field name made lowercase.
    d07ot = models.IntegerField(db_column='D07OT')  # Field name made lowercase.
    d08ot = models.IntegerField(db_column='D08OT')  # Field name made lowercase.
    d09ot = models.IntegerField(db_column='D09OT')  # Field name made lowercase.
    d10ot = models.IntegerField(db_column='D10OT')  # Field name made lowercase.
    d11ot = models.IntegerField(db_column='D11OT')  # Field name made lowercase.
    d12ot = models.IntegerField(db_column='D12OT')  # Field name made lowercase.
    d13ot = models.IntegerField(db_column='D13OT')  # Field name made lowercase.
    d14ot = models.IntegerField(db_column='D14OT')  # Field name made lowercase.
    d15ot = models.IntegerField(db_column='D15OT')  # Field name made lowercase.
    d16ot = models.IntegerField(db_column='D16OT')  # Field name made lowercase.
    d17ot = models.IntegerField(db_column='D17OT')  # Field name made lowercase.
    d18ot = models.IntegerField(db_column='D18OT')  # Field name made lowercase.
    d19ot = models.IntegerField(db_column='D19OT')  # Field name made lowercase.
    d20ot = models.IntegerField(db_column='D20OT')  # Field name made lowercase.
    d21ot = models.IntegerField(db_column='D21OT')  # Field name made lowercase.
    d22ot = models.IntegerField(db_column='D22OT')  # Field name made lowercase.
    d23ot = models.IntegerField(db_column='D23OT')  # Field name made lowercase.
    d24ot = models.IntegerField(db_column='D24OT')  # Field name made lowercase.
    d25ot = models.IntegerField(db_column='D25OT')  # Field name made lowercase.
    d26ot = models.IntegerField(db_column='D26OT')  # Field name made lowercase.
    d27ot = models.IntegerField(db_column='D27OT')  # Field name made lowercase.
    d28ot = models.IntegerField(db_column='D28OT')  # Field name made lowercase.
    d29ot = models.IntegerField(db_column='D29OT')  # Field name made lowercase.
    d30ot = models.IntegerField(db_column='D30OT')  # Field name made lowercase.
    d31ot = models.IntegerField(db_column='D31OT')  # Field name made lowercase.
    payot = models.IntegerField(db_column='PayOT')  # Field name made lowercase.
    nwage = models.DecimalField(db_column='Nwage', max_digits=18, decimal_places=2)  # Field name made lowercase.
    nhdays = models.DecimalField(db_column='NHdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    nearn = models.DecimalField(db_column='Nearn', max_digits=18, decimal_places=2)  # Field name made lowercase.
    otearn = models.DecimalField(db_column='OTearn', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_OTReg'


class EntOtsummary(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    otstart = models.DateTimeField(db_column='OTStart', blank=True, null=True)  # Field name made lowercase.
    otend = models.DateTimeField(db_column='OTEnd', blank=True, null=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    wage = models.DecimalField(db_column='Wage', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m1days = models.DecimalField(db_column='M1days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m2days = models.DecimalField(db_column='M2days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m3days = models.DecimalField(db_column='M3days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    totdays = models.DecimalField(db_column='Totdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    netamt = models.DecimalField(db_column='Netamt', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_OTSummary'


class EntPlantattachments(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantdocid = models.IntegerField(db_column='PlantdocID', blank=True, null=True)  # Field name made lowercase.
    attachmentdesc = models.CharField(db_column='Attachmentdesc', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    filename = models.CharField(db_column='Filename', max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    contenttype = models.CharField(db_column='ContentType', max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    length = models.IntegerField(db_column='Length')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Plantattachments'


class EntPlantdocuments(models.Model):
    plantdocid = models.AutoField(db_column='PlantdocID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    docid = models.IntegerField(db_column='DocID')  # Field name made lowercase.
    docame = models.CharField(db_column='Docame', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    alertbefore = models.IntegerField(db_column='Alertbefore')  # Field name made lowercase.
    refby = models.CharField(db_column='Refby', max_length=60, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    comments = models.TextField(db_column='Comments', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    regdt = models.DateTimeField(db_column='Regdt', blank=True, null=True)  # Field name made lowercase.
    expdt = models.DateTimeField(db_column='Expdt', blank=True, null=True)  # Field name made lowercase.
    alertfrom = models.DateTimeField(db_column='Alertfrom', blank=True, null=True)  # Field name made lowercase.
    completedon = models.DateTimeField(db_column='Completedon', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Plantdocuments'


class EntProftax(models.Model):
    id = models.IntegerField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    fromdate = models.DateTimeField(db_column='Fromdate')  # Field name made lowercase.
    todate = models.DateTimeField(db_column='Todate')  # Field name made lowercase.
    m1amt = models.DecimalField(db_column='M1amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m2amt = models.DecimalField(db_column='M2amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m3amt = models.DecimalField(db_column='M3amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m4amt = models.DecimalField(db_column='M4amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m5amt = models.DecimalField(db_column='M5amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m6amt = models.DecimalField(db_column='M6amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    totamt = models.DecimalField(db_column='Totamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d1amt = models.DecimalField(db_column='D1amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d2amt = models.DecimalField(db_column='D2amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d3amt = models.DecimalField(db_column='D3amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d4amt = models.DecimalField(db_column='D4amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d5amt = models.DecimalField(db_column='D5amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d6amt = models.DecimalField(db_column='D6amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    damt = models.DecimalField(db_column='Damt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    diffamt = models.DecimalField(db_column='Diffamt', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Proftax'


class EntSettlement(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    dol = models.DateTimeField(db_column='Dol', blank=True, null=True)  # Field name made lowercase.
    settledt = models.DateTimeField(db_column='Settledt', blank=True, null=True)  # Field name made lowercase.
    servicelength = models.CharField(db_column='Servicelength', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    payableservice = models.DecimalField(db_column='Payableservice', max_digits=18, decimal_places=2)  # Field name made lowercase.
    gsalary = models.DecimalField(db_column='Gsalary', max_digits=18, decimal_places=2)  # Field name made lowercase.
    salary = models.DecimalField(db_column='Salary', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wdays = models.DecimalField(db_column='Wdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    eldays = models.DecimalField(db_column='ELdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    unpaidmonth = models.TextField(db_column='Unpaidmonth', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    earnamt = models.DecimalField(db_column='Earnamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bonusper = models.DecimalField(db_column='Bonusper', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bonusamt = models.DecimalField(db_column='Bonusamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    elamt = models.DecimalField(db_column='ELamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    cldays = models.DecimalField(db_column='CLdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    clamt = models.DecimalField(db_column='CLamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    gratuityamt = models.DecimalField(db_column='Gratuityamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ptaxreturn = models.DecimalField(db_column='Ptaxreturn', max_digits=18, decimal_places=2)  # Field name made lowercase.
    refund = models.DecimalField(db_column='Refund', max_digits=18, decimal_places=2)  # Field name made lowercase.
    grossamt = models.DecimalField(db_column='Grossamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    saladv = models.DecimalField(db_column='Saladv', max_digits=18, decimal_places=2)  # Field name made lowercase.
    loanamt = models.DecimalField(db_column='Loanamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oded = models.DecimalField(db_column='Oded', max_digits=18, decimal_places=2)  # Field name made lowercase.
    dedamt = models.DecimalField(db_column='Dedamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    roff = models.DecimalField(db_column='Roff', max_digits=18, decimal_places=2)  # Field name made lowercase.
    netamt = models.DecimalField(db_column='Netamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    amtinwords = models.TextField(db_column='Amtinwords', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bnsdt = models.DateTimeField(db_column='Bnsdt', blank=True, null=True)  # Field name made lowercase.
    nsalamt = models.DecimalField(db_column='Nsalamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    remarks = models.TextField(db_column='Remarks', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    paidstatus = models.BooleanField(db_column='Paidstatus')  # Field name made lowercase.
    paydt = models.DateTimeField(db_column='Paydt', blank=True, null=True)  # Field name made lowercase.
    appstatus = models.CharField(db_column='Appstatus', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    releasestatus = models.CharField(db_column='Releasestatus', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Settlement'


class EntSettlementa(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    dol = models.DateTimeField(db_column='Dol', blank=True, null=True)  # Field name made lowercase.
    settledt = models.DateTimeField(db_column='Settledt', blank=True, null=True)  # Field name made lowercase.
    servicelength = models.CharField(db_column='Servicelength', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    payableservice = models.DecimalField(db_column='Payableservice', max_digits=18, decimal_places=2)  # Field name made lowercase.
    gsalary = models.DecimalField(db_column='Gsalary', max_digits=18, decimal_places=2)  # Field name made lowercase.
    salary = models.DecimalField(db_column='Salary', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wdays = models.DecimalField(db_column='Wdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    eldays = models.DecimalField(db_column='ELdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    unpaidmonth = models.TextField(db_column='Unpaidmonth', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    earnamt = models.DecimalField(db_column='Earnamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bonusper = models.DecimalField(db_column='Bonusper', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bonusamt = models.DecimalField(db_column='Bonusamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    elamt = models.DecimalField(db_column='ELamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    cldays = models.DecimalField(db_column='CLdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    clamt = models.DecimalField(db_column='CLamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    gratuityamt = models.DecimalField(db_column='Gratuityamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ptaxreturn = models.DecimalField(db_column='Ptaxreturn', max_digits=18, decimal_places=2)  # Field name made lowercase.
    refund = models.DecimalField(db_column='Refund', max_digits=18, decimal_places=2)  # Field name made lowercase.
    grossamt = models.DecimalField(db_column='Grossamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    saladv = models.DecimalField(db_column='Saladv', max_digits=18, decimal_places=2)  # Field name made lowercase.
    loanamt = models.DecimalField(db_column='Loanamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oded = models.DecimalField(db_column='Oded', max_digits=18, decimal_places=2)  # Field name made lowercase.
    dedamt = models.DecimalField(db_column='Dedamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    roff = models.DecimalField(db_column='Roff', max_digits=18, decimal_places=2)  # Field name made lowercase.
    netamt = models.DecimalField(db_column='Netamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    amtinwords = models.TextField(db_column='Amtinwords', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bnsdt = models.DateTimeField(db_column='Bnsdt', blank=True, null=True)  # Field name made lowercase.
    nsalamt = models.DecimalField(db_column='Nsalamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    remarks = models.TextField(db_column='Remarks', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    paidstatus = models.BooleanField(db_column='Paidstatus')  # Field name made lowercase.
    paydt = models.DateTimeField(db_column='Paydt', blank=True, null=True)  # Field name made lowercase.
    appstatus = models.CharField(db_column='Appstatus', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    releasestatus = models.CharField(db_column='Releasestatus', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_SettlementA'


class EntShiftschedule(models.Model):
    empid = models.IntegerField(db_column='EmpID', primary_key=True)  # Field name made lowercase. The composite primary key (EmpID, Attndt) found, that is not supported. The first column is selected.
    attndt = models.DateField(db_column='Attndt')  # Field name made lowercase.
    shiftcode = models.CharField(db_column='Shiftcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    ashiftcode = models.CharField(db_column='Ashiftcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='PlantCode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Shiftschedule'
        unique_together = (('empid', 'attndt'),)


class EntTransfer(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    trndate = models.DateTimeField(db_column='Trndate')  # Field name made lowercase.
    fcapacityid = models.IntegerField(db_column='FCapacityID')  # Field name made lowercase.
    tcapacityid = models.IntegerField(db_column='TCapacityID')  # Field name made lowercase.
    tfrreason = models.CharField(db_column='Tfrreason', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    appstatus = models.CharField(db_column='Appstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    comments = models.CharField(db_column='Comments', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Transfer'





class EntWatimecard(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    weekstart = models.DateTimeField(db_column='Weekstart', blank=True, null=True)  # Field name made lowercase.
    weekend = models.DateTimeField(db_column='Weekend', blank=True, null=True)  # Field name made lowercase.
    d01in = models.DateTimeField(db_column='D01In', blank=True, null=True)  # Field name made lowercase.
    d01out = models.DateTimeField(db_column='D01Out', blank=True, null=True)  # Field name made lowercase.
    d01shift = models.DecimalField(db_column='D01Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d01ot = models.IntegerField(db_column='D01OT')  # Field name made lowercase.
    d01attn = models.CharField(db_column='D01Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d02in = models.DateTimeField(db_column='D02In', blank=True, null=True)  # Field name made lowercase.
    d02out = models.DateTimeField(db_column='D02Out', blank=True, null=True)  # Field name made lowercase.
    d02shift = models.DecimalField(db_column='D02Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d02ot = models.IntegerField(db_column='D02OT')  # Field name made lowercase.
    d02attn = models.CharField(db_column='D02Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d03in = models.DateTimeField(db_column='D03In', blank=True, null=True)  # Field name made lowercase.
    d03out = models.DateTimeField(db_column='D03Out', blank=True, null=True)  # Field name made lowercase.
    d03shift = models.DecimalField(db_column='D03Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d03ot = models.IntegerField(db_column='D03OT')  # Field name made lowercase.
    d03attn = models.CharField(db_column='D03Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d04in = models.DateTimeField(db_column='D04In', blank=True, null=True)  # Field name made lowercase.
    d04out = models.DateTimeField(db_column='D04Out', blank=True, null=True)  # Field name made lowercase.
    d04shift = models.DecimalField(db_column='D04Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d04ot = models.IntegerField(db_column='D04OT')  # Field name made lowercase.
    d04attn = models.CharField(db_column='D04Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d05in = models.DateTimeField(db_column='D05In', blank=True, null=True)  # Field name made lowercase.
    d05out = models.DateTimeField(db_column='D05Out', blank=True, null=True)  # Field name made lowercase.
    d05shift = models.DecimalField(db_column='D05Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d05ot = models.IntegerField(db_column='D05OT')  # Field name made lowercase.
    d05attn = models.CharField(db_column='D05Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d06in = models.DateTimeField(db_column='D06In', blank=True, null=True)  # Field name made lowercase.
    d06out = models.DateTimeField(db_column='D06Out', blank=True, null=True)  # Field name made lowercase.
    d06shift = models.DecimalField(db_column='D06Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d06ot = models.IntegerField(db_column='D06OT')  # Field name made lowercase.
    d06attn = models.CharField(db_column='D06Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d07in = models.DateTimeField(db_column='D07In', blank=True, null=True)  # Field name made lowercase.
    d07out = models.DateTimeField(db_column='D07Out', blank=True, null=True)  # Field name made lowercase.
    d07shift = models.DecimalField(db_column='D07Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d07ot = models.IntegerField(db_column='D07OT')  # Field name made lowercase.
    d07attn = models.CharField(db_column='D07Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d08in = models.DateTimeField(db_column='D08In', blank=True, null=True)  # Field name made lowercase.
    d08out = models.DateTimeField(db_column='D08Out', blank=True, null=True)  # Field name made lowercase.
    d08shift = models.DecimalField(db_column='D08Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d08ot = models.IntegerField(db_column='D08OT')  # Field name made lowercase.
    d08attn = models.CharField(db_column='D08Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d09in = models.DateTimeField(db_column='D09In', blank=True, null=True)  # Field name made lowercase.
    d09out = models.DateTimeField(db_column='D09Out', blank=True, null=True)  # Field name made lowercase.
    d09shift = models.DecimalField(db_column='D09Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d09ot = models.IntegerField(db_column='D09OT')  # Field name made lowercase.
    d09attn = models.CharField(db_column='D09Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    prdays = models.DecimalField(db_column='PRdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    payot = models.IntegerField(db_column='PayOT')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Watimecard'


class EntWbsalary(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    weekid = models.IntegerField(db_column='WeekID')  # Field name made lowercase.
    weekstart = models.DateTimeField(db_column='Weekstart')  # Field name made lowercase.
    weekend = models.DateTimeField(db_column='Weekend')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    shiftwage = models.DecimalField(db_column='Shiftwage', max_digits=18, decimal_places=2)  # Field name made lowercase.
    diffot = models.DecimalField(db_column='Diffot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    diffotamt = models.DecimalField(db_column='Diffotamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    releasestatus = models.CharField(db_column='Releasestatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    paidstatus = models.BooleanField(db_column='Paidstatus')  # Field name made lowercase.
    paiddetails = models.CharField(db_column='Paiddetails', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    canded = models.DecimalField(db_column='Canded', max_digits=18, decimal_places=2)  # Field name made lowercase.
    loanded = models.DecimalField(db_column='Loanded', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oded1 = models.DecimalField(db_column='Oded1', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oded2 = models.DecimalField(db_column='Oded2', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oded3 = models.DecimalField(db_column='Oded3', max_digits=18, decimal_places=2)  # Field name made lowercase.
    dtot = models.DecimalField(db_column='Dtot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ntot = models.DecimalField(db_column='Ntot', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Wbsalary'


class EntWbtimecard(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    weekstart = models.DateTimeField(db_column='Weekstart', blank=True, null=True)  # Field name made lowercase.
    weekend = models.DateTimeField(db_column='Weekend', blank=True, null=True)  # Field name made lowercase.
    d01in = models.DateTimeField(db_column='D01In', blank=True, null=True)  # Field name made lowercase.
    d01out = models.DateTimeField(db_column='D01Out', blank=True, null=True)  # Field name made lowercase.
    d01shift = models.DecimalField(db_column='D01Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d01ot = models.IntegerField(db_column='D01OT')  # Field name made lowercase.
    d01attn = models.CharField(db_column='D01Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d02in = models.DateTimeField(db_column='D02In', blank=True, null=True)  # Field name made lowercase.
    d02out = models.DateTimeField(db_column='D02Out', blank=True, null=True)  # Field name made lowercase.
    d02shift = models.DecimalField(db_column='D02Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d02ot = models.IntegerField(db_column='D02OT')  # Field name made lowercase.
    d02attn = models.CharField(db_column='D02Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d03in = models.DateTimeField(db_column='D03In', blank=True, null=True)  # Field name made lowercase.
    d03out = models.DateTimeField(db_column='D03Out', blank=True, null=True)  # Field name made lowercase.
    d03shift = models.DecimalField(db_column='D03Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d03ot = models.IntegerField(db_column='D03OT')  # Field name made lowercase.
    d03attn = models.CharField(db_column='D03Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d04in = models.DateTimeField(db_column='D04In', blank=True, null=True)  # Field name made lowercase.
    d04out = models.DateTimeField(db_column='D04Out', blank=True, null=True)  # Field name made lowercase.
    d04shift = models.DecimalField(db_column='D04Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d04ot = models.IntegerField(db_column='D04OT')  # Field name made lowercase.
    d04attn = models.CharField(db_column='D04Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d05in = models.DateTimeField(db_column='D05In', blank=True, null=True)  # Field name made lowercase.
    d05out = models.DateTimeField(db_column='D05Out', blank=True, null=True)  # Field name made lowercase.
    d05shift = models.DecimalField(db_column='D05Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d05ot = models.IntegerField(db_column='D05OT')  # Field name made lowercase.
    d05attn = models.CharField(db_column='D05Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d06in = models.DateTimeField(db_column='D06In', blank=True, null=True)  # Field name made lowercase.
    d06out = models.DateTimeField(db_column='D06Out', blank=True, null=True)  # Field name made lowercase.
    d06shift = models.DecimalField(db_column='D06Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d06ot = models.IntegerField(db_column='D06OT')  # Field name made lowercase.
    d06attn = models.CharField(db_column='D06Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d07in = models.DateTimeField(db_column='D07In', blank=True, null=True)  # Field name made lowercase.
    d07out = models.DateTimeField(db_column='D07Out', blank=True, null=True)  # Field name made lowercase.
    d07shift = models.DecimalField(db_column='D07Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d07ot = models.IntegerField(db_column='D07OT')  # Field name made lowercase.
    d07attn = models.CharField(db_column='D07Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d08in = models.DateTimeField(db_column='D08In', blank=True, null=True)  # Field name made lowercase.
    d08out = models.DateTimeField(db_column='D08Out', blank=True, null=True)  # Field name made lowercase.
    d08shift = models.DecimalField(db_column='D08Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d08ot = models.IntegerField(db_column='D08OT')  # Field name made lowercase.
    d08attn = models.CharField(db_column='D08Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d09in = models.DateTimeField(db_column='D09In', blank=True, null=True)  # Field name made lowercase.
    d09out = models.DateTimeField(db_column='D09Out', blank=True, null=True)  # Field name made lowercase.
    d09shift = models.DecimalField(db_column='D09Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d09ot = models.IntegerField(db_column='D09OT')  # Field name made lowercase.
    d09attn = models.CharField(db_column='D09Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    prdays = models.DecimalField(db_column='PRdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    payot = models.IntegerField(db_column='PayOT')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Wbtimecard'


class EntWearning(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    wsalaryid = models.IntegerField(db_column='WsalaryID', blank=True, null=True)  # Field name made lowercase.
    weekid = models.IntegerField(db_column='WeekID')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    salcode = models.CharField(db_column='Salcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    salamt = models.DecimalField(db_column='Salamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    earnamt = models.DecimalField(db_column='Earnamt', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Wearning'

class EntWsalary(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    weekid = models.IntegerField(db_column='WeekID')  # Field name made lowercase.
    weekstart = models.DateTimeField(db_column='Weekstart')  # Field name made lowercase.
    weekend = models.DateTimeField(db_column='Weekend')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    a01 = models.DecimalField(db_column='A01', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a02 = models.DecimalField(db_column='A02', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a03 = models.DecimalField(db_column='A03', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a04 = models.DecimalField(db_column='A04', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a05 = models.DecimalField(db_column='A05', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a06 = models.DecimalField(db_column='A06', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a07 = models.DecimalField(db_column='A07', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a08 = models.DecimalField(db_column='A08', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a09 = models.DecimalField(db_column='A09', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a10 = models.DecimalField(db_column='A10', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a11 = models.DecimalField(db_column='A11', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a12 = models.DecimalField(db_column='A12', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a13 = models.DecimalField(db_column='A13', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a14 = models.DecimalField(db_column='A14', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a15 = models.DecimalField(db_column='A15', max_digits=18, decimal_places=2)  # Field name made lowercase.
    atot = models.DecimalField(db_column='Atot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e01 = models.DecimalField(db_column='E01', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e02 = models.DecimalField(db_column='E02', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e03 = models.DecimalField(db_column='E03', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e04 = models.DecimalField(db_column='E04', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e05 = models.DecimalField(db_column='E05', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e06 = models.DecimalField(db_column='E06', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e07 = models.DecimalField(db_column='E07', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e08 = models.DecimalField(db_column='E08', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e09 = models.DecimalField(db_column='E09', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e10 = models.DecimalField(db_column='E10', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e11 = models.DecimalField(db_column='E11', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e12 = models.DecimalField(db_column='E12', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e13 = models.DecimalField(db_column='E13', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e14 = models.DecimalField(db_column='E14', max_digits=18, decimal_places=2)  # Field name made lowercase.
    e15 = models.DecimalField(db_column='E15', max_digits=18, decimal_places=2)  # Field name made lowercase.
    etot = models.DecimalField(db_column='Etot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wdays = models.DecimalField(db_column='Wdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    aldays = models.DecimalField(db_column='ALdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    fldays = models.DecimalField(db_column='FLdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wodays = models.DecimalField(db_column='WOdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wwodays = models.DecimalField(db_column='Wwodays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wfldays = models.DecimalField(db_column='Wfldays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oth = models.DecimalField(db_column='Oth', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wamt = models.DecimalField(db_column='Wamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    alamt = models.DecimalField(db_column='Alamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    flamt = models.DecimalField(db_column='Flamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    woamt = models.DecimalField(db_column='WOamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wwoamt = models.DecimalField(db_column='Wwoamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wflamt = models.DecimalField(db_column='Wflamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    othamt = models.DecimalField(db_column='Othamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    gramt = models.DecimalField(db_column='Gramt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d01 = models.DecimalField(db_column='D01', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d02 = models.DecimalField(db_column='D02', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d03 = models.DecimalField(db_column='D03', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d04 = models.DecimalField(db_column='D04', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d05 = models.DecimalField(db_column='D05', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d06 = models.DecimalField(db_column='D06', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d07 = models.DecimalField(db_column='D07', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d08 = models.DecimalField(db_column='D08', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d09 = models.DecimalField(db_column='D09', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d10 = models.DecimalField(db_column='D10', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d11 = models.DecimalField(db_column='D11', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d12 = models.DecimalField(db_column='D12', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d13 = models.DecimalField(db_column='D13', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d14 = models.DecimalField(db_column='D14', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d15 = models.DecimalField(db_column='D15', max_digits=18, decimal_places=2)  # Field name made lowercase.
    dtot = models.DecimalField(db_column='Dtot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ntot = models.DecimalField(db_column='Ntot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    pftot = models.DecimalField(db_column='Pftot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    pstot = models.DecimalField(db_column='Pstot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    esitot = models.DecimalField(db_column='Esitot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    erpf = models.DecimalField(db_column='Erpf', max_digits=18, decimal_places=2)  # Field name made lowercase.
    erps = models.DecimalField(db_column='Erps', max_digits=18, decimal_places=2)  # Field name made lowercase.
    eresi = models.DecimalField(db_column='ErEsi', max_digits=18, decimal_places=2)  # Field name made lowercase.
    totdays = models.DecimalField(db_column='Totdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    totwdays = models.DecimalField(db_column='Totwdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    lopdays = models.DecimalField(db_column='Lopdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    workdays = models.DecimalField(db_column='Workdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    erpftot = models.DecimalField(db_column='Erpftot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    pfstatus = models.BooleanField(db_column='PFstatus')  # Field name made lowercase.
    psstatus = models.BooleanField(db_column='PSstatus')  # Field name made lowercase.
    esistatus = models.BooleanField(db_column='ESIstatus')  # Field name made lowercase.
    vpf = models.DecimalField(db_column='Vpf', max_digits=18, decimal_places=2)  # Field name made lowercase.
    remarks = models.CharField(db_column='Remarks', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    approvalstatus = models.CharField(db_column='Approvalstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    releasestatus = models.CharField(db_column='Releasestatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    paystat = models.BooleanField(db_column='Paystat')  # Field name made lowercase.
    paydt = models.DateTimeField(db_column='Paydt', blank=True, null=True)  # Field name made lowercase.     
    lopamt = models.DecimalField(db_column='Lopamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    busscode = models.CharField(db_column='Busscode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    deptid = models.IntegerField(db_column='DeptID', blank=True, null=True)  # Field name made lowercase.    
    sdeptid = models.IntegerField(db_column='SDeptID', blank=True, null=True)  # Field name made lowercase.  
    desigid = models.IntegerField(db_column='DesigID', blank=True, null=True)  # Field name made lowercase.  
    catgid = models.IntegerField(db_column='CatgID', blank=True, null=True)  # Field name made lowercase.    
    scatgid = models.IntegerField(db_column='SCatgID', blank=True, null=True)  # Field name made lowercase.  
    secid = models.IntegerField(db_column='SecID', blank=True, null=True)  # Field name made lowercase.      
    gradeid = models.IntegerField(db_column='GradeID', blank=True, null=True)  # Field name made lowercase.  
    f11grpid = models.IntegerField(db_column='F11grpID', blank=True, null=True)  # Field name made lowercase.
    payid = models.IntegerField(db_column='PayID', blank=True, null=True)  # Field name made lowercase.      
    bankid = models.IntegerField(db_column='BankID', blank=True, null=True)  # Field name made lowercase.    
    bankcode = models.CharField(db_column='Bankcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    branchcode = models.CharField(db_column='Branchcode', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ifscode = models.CharField(db_column='IFScode', max_length=11, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bankacno = models.CharField(db_column='Bankacno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    curcode = models.CharField(db_column='Curcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    curvalue = models.DecimalField(db_column='Curvalue', max_digits=18, decimal_places=2)  # Field name made lowercase.
    fcuramt = models.DecimalField(db_column='Fcuramt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bnsopshift = models.DecimalField(db_column='Bnsopshift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bnsopamt = models.DecimalField(db_column='Bnsopamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bnsclshift = models.DecimalField(db_column='Bnsclshift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bnsclamt = models.DecimalField(db_column='Bnsclamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    amtinwords = models.TextField(db_column='Amtinwords', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Wsalary'

class EntPlanttransfer(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    tfrdt = models.DateTimeField(db_column='Tfrdt')  # Field name made lowercase.
    effdt = models.DateTimeField(db_column='Effdt')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    fplantcode = models.CharField(db_column='Fplantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    fcapacityid = models.IntegerField(db_column='FcapacityID')  # Field name made lowercase.
    fdeptid = models.IntegerField(db_column='FdeptID')  # Field name made lowercase.
    fsubdeptid = models.IntegerField(db_column='FsubdeptID')  # Field name made lowercase.
    fdesigid = models.IntegerField(db_column='FdesigID')  # Field name made lowercase.
    tplantcode = models.CharField(db_column='Tplantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    tcapacityid = models.IntegerField(db_column='TcapacityID')  # Field name made lowercase.
    tdeptid = models.IntegerField(db_column='TdeptID')  # Field name made lowercase.
    tsubdeptid = models.IntegerField(db_column='TsubdeptID')  # Field name made lowercase.
    tdesigid = models.CharField(db_column='TdesigID', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    islock = models.BooleanField(db_column='Islock')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    asrgrpid = models.IntegerField(db_column='AsrgrpID', blank=True, null=True)  # Field name made lowercase.    
    ashiftcode = models.CharField(db_column='Ashiftcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Planttransfer'

class EntWtimecard(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    weekstart = models.DateTimeField(db_column='Weekstart', blank=True, null=True)  # Field name made lowercase.
    weekend = models.DateTimeField(db_column='Weekend', blank=True, null=True)  # Field name made lowercase.
    d01in = models.DateTimeField(db_column='D01In', blank=True, null=True)  # Field name made lowercase.
    d01out = models.DateTimeField(db_column='D01Out', blank=True, null=True)  # Field name made lowercase.
    d01shift = models.DecimalField(db_column='D01Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d01ot = models.IntegerField(db_column='D01OT')  # Field name made lowercase.
    d01attn = models.CharField(db_column='D01Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d02in = models.DateTimeField(db_column='D02In', blank=True, null=True)  # Field name made lowercase.
    d02out = models.DateTimeField(db_column='D02Out', blank=True, null=True)  # Field name made lowercase.
    d02shift = models.DecimalField(db_column='D02Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d02ot = models.IntegerField(db_column='D02OT')  # Field name made lowercase.
    d02attn = models.CharField(db_column='D02Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d03in = models.DateTimeField(db_column='D03In', blank=True, null=True)  # Field name made lowercase.
    d03out = models.DateTimeField(db_column='D03Out', blank=True, null=True)  # Field name made lowercase.
    d03shift = models.DecimalField(db_column='D03Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d03ot = models.IntegerField(db_column='D03OT')  # Field name made lowercase.
    d03attn = models.CharField(db_column='D03Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d04in = models.DateTimeField(db_column='D04In', blank=True, null=True)  # Field name made lowercase.
    d04out = models.DateTimeField(db_column='D04Out', blank=True, null=True)  # Field name made lowercase.
    d04shift = models.DecimalField(db_column='D04Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d04ot = models.IntegerField(db_column='D04OT')  # Field name made lowercase.
    d04attn = models.CharField(db_column='D04Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d05in = models.DateTimeField(db_column='D05In', blank=True, null=True)  # Field name made lowercase.
    d05out = models.DateTimeField(db_column='D05Out', blank=True, null=True)  # Field name made lowercase.
    d05shift = models.DecimalField(db_column='D05Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d05ot = models.IntegerField(db_column='D05OT')  # Field name made lowercase.
    d05attn = models.CharField(db_column='D05Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d06in = models.DateTimeField(db_column='D06In', blank=True, null=True)  # Field name made lowercase.
    d06out = models.DateTimeField(db_column='D06Out', blank=True, null=True)  # Field name made lowercase.
    d06shift = models.DecimalField(db_column='D06Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d06ot = models.IntegerField(db_column='D06OT')  # Field name made lowercase.
    d06attn = models.CharField(db_column='D06Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d07in = models.DateTimeField(db_column='D07In', blank=True, null=True)  # Field name made lowercase.
    d07out = models.DateTimeField(db_column='D07Out', blank=True, null=True)  # Field name made lowercase.
    d07shift = models.DecimalField(db_column='D07Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d07ot = models.IntegerField(db_column='D07OT')  # Field name made lowercase.
    d07attn = models.CharField(db_column='D07Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d08in = models.DateTimeField(db_column='D08In', blank=True, null=True)  # Field name made lowercase.
    d08out = models.DateTimeField(db_column='D08Out', blank=True, null=True)  # Field name made lowercase.
    d08shift = models.DecimalField(db_column='D08Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d08ot = models.IntegerField(db_column='D08OT')  # Field name made lowercase.
    d08attn = models.CharField(db_column='D08Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d09in = models.DateTimeField(db_column='D09In', blank=True, null=True)  # Field name made lowercase.
    d09out = models.DateTimeField(db_column='D09Out', blank=True, null=True)  # Field name made lowercase.
    d09shift = models.DecimalField(db_column='D09Shift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d09ot = models.IntegerField(db_column='D09OT')  # Field name made lowercase.
    d09attn = models.CharField(db_column='D09Attn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    prdays = models.DecimalField(db_column='PRdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    payot = models.IntegerField(db_column='PayOT')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Wtimecard'


class EntXdeductions(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    fromdt = models.DateTimeField(db_column='Fromdt')  # Field name made lowercase.
    todt = models.DateTimeField(db_column='Todt')  # Field name made lowercase.
    dedmode = models.CharField(db_column='Dedmode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    refid = models.IntegerField(db_column='RefID', blank=True, null=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID', blank=True, null=True)  # Field name made lowercase.
    deddt = models.DateTimeField(db_column='Deddt', blank=True, null=True)  # Field name made lowercase.
    canded = models.DecimalField(db_column='Canded', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oded1 = models.DecimalField(db_column='Oded1', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oded2 = models.DecimalField(db_column='Oded2', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oded3 = models.DecimalField(db_column='Oded3', max_digits=18, decimal_places=2)  # Field name made lowercase.
    dedtot = models.DecimalField(db_column='Dedtot', max_digits=21, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Xdeductions'


class Essldata(models.Model):
    id = models.IntegerField(db_column='ID', primary_key=True)  # Field name made lowercase.
    eno = models.CharField(db_column='Eno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    logdatetime = models.DateTimeField(db_column='Logdatetime')  # Field name made lowercase.
    mcid = models.IntegerField(db_column='Mcid', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Essldata'


class Esslrawdata(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    eno = models.CharField(db_column='Eno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    logdatetime = models.DateTimeField(db_column='Logdatetime')  # Field name made lowercase.
    flag = models.CharField(db_column='Flag', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mcid = models.CharField(db_column='Mcid', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Esslrawdata'


class Fingerdata(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    mcno = models.IntegerField(db_column='Mcno')  # Field name made lowercase.
    enabled = models.BooleanField(db_column='Enabled', blank=True, null=True)  # Field name made lowercase.
    enroll = models.CharField(db_column='Enroll', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    findex = models.IntegerField(db_column='FIndex', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    password = models.CharField(db_column='Password', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    privilege = models.IntegerField(db_column='Privilege', blank=True, null=True)  # Field name made lowercase.
    tmpdata = models.TextField(db_column='Tmpdata', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    iflag = models.IntegerField(db_column='iFlag', blank=True, null=True)  # Field name made lowercase.
    tmplength = models.IntegerField(db_column='TmpLength', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'FingerData'


class GennhrAudit(models.Model):
    datetime = models.DateTimeField()
    ip = models.CharField(max_length=40, db_collation='SQL_Latin1_General_CP1_CI_AS')
    user = models.CharField(max_length=300, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    table = models.CharField(max_length=300, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    action = models.CharField(max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS')
    description = models.TextField(db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # This field type is a guess.

    class Meta:
        managed = False
        db_table = 'GennHR_audit'


class GennhrNoti(models.Model):
    message = models.TextField(db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # This field type is a guess.
    user = models.CharField(max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    provider = models.CharField(max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    title = models.CharField(max_length=300, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    url = models.TextField(db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # This field type is a guess.
    icon = models.CharField(max_length=300, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    created = models.DateTimeField(blank=True, null=True)
    expire = models.DateTimeField(blank=True, null=True)
    type = models.IntegerField(blank=True, null=True)
    group = models.CharField(max_length=200, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'GennHR_noti'


class GennhrSettings(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    type = models.IntegerField(db_column='TYPE', blank=True, null=True)  # Field name made lowercase.   
    name = models.CharField(db_column='NAME', max_length=300, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    username = models.CharField(db_column='USERNAME', max_length=300, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cookie = models.CharField(db_column='COOKIE', max_length=500, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    search = models.TextField(db_column='SEARCH', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tablename = models.CharField(db_column='TABLENAME', max_length=300, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    page = models.CharField(db_column='PAGE', max_length=300, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'GennHR_settings'

class GennhrUsers(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    username = models.CharField(max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    password = models.CharField(max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    email = models.CharField(max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    fullname = models.CharField(max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    groupid = models.CharField(max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    active = models.IntegerField(blank=True, null=True)
    ext_security_id = models.CharField(max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    usertype = models.CharField(db_column='Usertype', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isapprover = models.BooleanField(db_column='Isapprover')  # Field name made lowercase.
    orglevel = models.IntegerField(db_column='Orglevel', blank=True, null=True)  # Field name made lowercase.
    parentlevel = models.IntegerField(db_column='Parentlevel', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'GennHR_users'


class MasActshift(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    shiftcode = models.CharField(db_column='Shiftcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    shiftin = models.TimeField(db_column='Shiftin', blank=True, null=True)  # Field name made lowercase.
    shiftout = models.TimeField(db_column='Shiftout', blank=True, null=True)  # Field name made lowercase.
    fnshift = models.DecimalField(db_column='FNshift', max_digits=6, decimal_places=3)  # Field name made lowercase.
    anshift = models.DecimalField(db_column='ANshift', max_digits=6, decimal_places=3)  # Field name made lowercase.
    regshift = models.DecimalField(db_column='Regshift', max_digits=6, decimal_places=3)  # Field name made lowercase.
    rotshift = models.DecimalField(db_column='ROTshift', max_digits=6, decimal_places=3)  # Field name made lowercase.
    botshift = models.DecimalField(db_column='BOTshift', max_digits=6, decimal_places=3)  # Field name made lowercase.
    xotshift = models.DecimalField(db_column='XOTshift', max_digits=6, decimal_places=3)  # Field name made lowercase.
    totshift = models.DecimalField(db_column='Totshift', max_digits=10, decimal_places=3, blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    in1 = models.TimeField(db_column='In1', blank=True, null=True)  # Field name made lowercase.
    in2 = models.TimeField(db_column='In2', blank=True, null=True)  # Field name made lowercase.
    out1 = models.TimeField(db_column='Out1', blank=True, null=True)  # Field name made lowercase.
    out2 = models.TimeField(db_column='Out2', blank=True, null=True)  # Field name made lowercase.
    ain1 = models.DateTimeField(db_column='AIn1', blank=True, null=True)  # Field name made lowercase.
    ain2 = models.DateTimeField(db_column='AIn2', blank=True, null=True)  # Field name made lowercase.
    aout1 = models.DateTimeField(db_column='AOut1', blank=True, null=True)  # Field name made lowercase.
    aout2 = models.DateTimeField(db_column='AOut2', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Actshift'


class MasAdjreason(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    adjreason = models.CharField(db_column='Adjreason', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Adjreason'


class MasAgent(models.Model):
    agentid = models.AutoField(db_column='AgentID', primary_key=True)  # Field name made lowercase.
    agentcode = models.CharField(db_column='Agentcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    agentname = models.CharField(db_column='Agentname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    plotno = models.CharField(db_column='Plotno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    street = models.CharField(db_column='Street', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    town = models.CharField(db_column='Town', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    locid = models.IntegerField(db_column='LocID', blank=True, null=True)  # Field name made lowercase.
    locname = models.CharField(db_column='Locname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    talukname = models.CharField(db_column='Talukname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    districtname = models.CharField(db_column='Districtname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    statename = models.CharField(db_column='Statename', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    countryname = models.CharField(db_column='Countryname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pincode = models.CharField(db_column='Pincode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    telno = models.CharField(db_column='Telno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    faxno = models.CharField(db_column='Faxno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    website = models.CharField(db_column='Website', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    onecommstatus = models.BooleanField(db_column='Onecommstatus')  # Field name made lowercase.
    onecomm = models.DecimalField(db_column='Onecomm', max_digits=18, decimal_places=2)  # Field name made lowercase.     
    commcalc = models.CharField(db_column='Commcalc', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    commamt = models.DecimalField(db_column='Commamt', max_digits=18, decimal_places=2)  # Field name made lowercase.     
    minshift = models.DecimalField(db_column='Minshift', max_digits=18, decimal_places=2)  # Field name made lowercase.   
    retentiondays = models.IntegerField(db_column='Retentiondays')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.      
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.      
    filename = models.CharField(db_column='Filename', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    payid = models.IntegerField(db_column='PayID', blank=True, null=True)  # Field name made lowercase.
    bankacno = models.CharField(db_column='Bankacno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bankcode = models.CharField(db_column='Bankcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ifscode = models.CharField(db_column='IFScode', max_length=11, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    branchname = models.CharField(db_column='Branchname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    aadhaarno = models.CharField(db_column='Aadhaarno', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    panno = models.CharField(db_column='Panno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    length = models.IntegerField(db_column='Length', blank=True, null=True)  # Field name made lowercase.
    contenttype = models.TextField(db_column='ContentType', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Agent'


class MasAgentdocs(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    agentid = models.IntegerField(db_column='AgentID')  # Field name made lowercase.
    docid = models.IntegerField(db_column='DocID')  # Field name made lowercase.
    docno = models.CharField(db_column='Docno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    docname = models.TextField(db_column='Docname', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    filename = models.CharField(db_column='Filename', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    length = models.IntegerField(db_column='Length')  # Field name made lowercase.
    contenttype = models.CharField(db_column='ContentType', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Agentdocs'


class MasAgerange(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    agerange = models.CharField(db_column='Agerange', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    agefrom = models.IntegerField(db_column='Agefrom')  # Field name made lowercase.
    ageto = models.IntegerField(db_column='Ageto')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Agerange'


class MasArea(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    areaname = models.CharField(db_column='Areaname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Area'


class MasAttnincdet(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    attnincmasid = models.IntegerField(db_column='AttnincmasID')  # Field name made lowercase.
    lfrom = models.DecimalField(db_column='Lfrom', max_digits=18, decimal_places=2)  # Field name made lowercase.
    lto = models.DecimalField(db_column='Lto', max_digits=18, decimal_places=2)  # Field name made lowercase.
    incamt = models.DecimalField(db_column='Incamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Attnincdet'


class MasAttnincmas(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    attnincdesc = models.CharField(db_column='Attnincdesc', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Attnincmas'


class MasAutoshiftdetails(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    autoshiftgrpid = models.IntegerField(db_column='AutoshiftgrpID')  # Field name made lowercase.
    shiftcode = models.CharField(db_column='Shiftcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isdefault = models.BooleanField(db_column='Isdefault')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Autoshiftdetails'


class MasAutoshiftgroup(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    srgrpname = models.CharField(db_column='Srgrpname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Autoshiftgroup'


class MasBank(models.Model):
    bankcode = models.CharField(db_column='Bankcode', primary_key=True, max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    bankname = models.CharField(db_column='Bankname', max_length=75, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Bank'


class MasBankbranch(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    ifscode = models.CharField(db_column='IFScode', max_length=11, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    bankcode = models.CharField(db_column='Bankcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    branchname = models.CharField(db_column='Branchname', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    micrcode = models.CharField(db_column='Micrcode', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    address = models.CharField(db_column='Address', max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    contactno = models.CharField(db_column='Contactno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    city = models.CharField(db_column='City', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    district = models.CharField(db_column='District', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    state = models.CharField(db_column='State', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Bankbranch'


class MasBiodevice(models.Model):
    id = models.IntegerField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    devip = models.CharField(db_column='DevIP', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    devlocation = models.CharField(db_column='Devlocation', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    devport = models.IntegerField(db_column='Devport')  # Field name made lowercase.
    devtype = models.CharField(db_column='Devtype', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isattn = models.BooleanField(db_column='Isattn')  # Field name made lowercase.
    attnmode = models.CharField(db_column='Attnmode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    lat = models.DecimalField(db_column='Lat', max_digits=18, decimal_places=9)  # Field name made lowercase.
    lng = models.DecimalField(db_column='Lng', max_digits=18, decimal_places=9)  # Field name made lowercase.
    geolocation = models.TextField(db_column='Geolocation', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Biodevice'


class MasBlock(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    eno = models.CharField(db_column='Eno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    mcno = models.IntegerField(db_column='Mcno')  # Field name made lowercase.
    ipaddr = models.CharField(db_column='Ipaddr', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    reason = models.CharField(db_column='Reason', max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Block'


class MasBloodgrp(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    bgname = models.CharField(db_column='Bgname', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Bloodgrp'


class MasBnssetting(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    sflength = models.IntegerField(db_column='SFlength')  # Field name made lowercase.
    stlength = models.IntegerField(db_column='STlength')  # Field name made lowercase.
    fdays = models.DecimalField(db_column='Fdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    tdays = models.DecimalField(db_column='Tdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bnsper = models.DecimalField(db_column='Bnsper', max_digits=18, decimal_places=2)  # Field name made lowercase.
    isel = models.BooleanField(db_column='IsEL')  # Field name made lowercase.
    iscl = models.BooleanField(db_column='IsCL')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Bnssetting'
        


class MasBonusgen(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    bnsfrom = models.DateTimeField(db_column='Bnsfrom')  # Field name made lowercase.
    bnsto = models.DateTimeField(db_column='Bnsto')  # Field name made lowercase.
    isprocessed = models.CharField(db_column='Isprocessed', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Bonusgen'


class MasBusiness(models.Model):
    busscode = models.CharField(db_column='Busscode', primary_key=True, max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    bussname = models.CharField(db_column='Bussname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    plotno = models.CharField(db_column='Plotno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    streetname = models.CharField(db_column='Streetname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    townname = models.CharField(db_column='Townname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    locid = models.IntegerField(db_column='LocID', blank=True, null=True)  # Field name made lowercase.
    locname = models.CharField(db_column='Locname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    talukname = models.CharField(db_column='Talukname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    districtname = models.CharField(db_column='Districtname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    statename = models.CharField(db_column='Statename', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    countryname = models.CharField(db_column='Countryname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pincode = models.CharField(db_column='Pincode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    telno = models.CharField(db_column='Telno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    faxno = models.CharField(db_column='Faxno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    website = models.CharField(db_column='Website', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    logo = models.TextField(db_column='Logo', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    temppath = models.TextField(db_column='TempPath', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    emppath = models.TextField(db_column='EmpPath', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    signpath = models.TextField(db_column='SignPath', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    slogo = models.TextField(db_column='SLogo', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Business'
        
class MasChklist(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    chklistname = models.CharField(db_column='Chklistname', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    chktype = models.CharField(db_column='Chktype', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isreq = models.BooleanField(db_column='Isreq')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=18, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Chklist'


class MasClientLocation(models.Model):
    name = models.CharField(max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS')
    latitude = models.DecimalField(max_digits=10, decimal_places=7)
    longitude = models.DecimalField(max_digits=10, decimal_places=7)
    allowed_radius_m = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'Mas_Client_Location'


class MasCountry(models.Model):
    countrycode = models.CharField(db_column='Countrycode', primary_key=True, max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    countryname = models.CharField(db_column='Countryname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    nationality = models.CharField(db_column='Nationality', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Country'


class MasCurhistory(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    smonth = models.DateTimeField(db_column='Smonth')  # Field name made lowercase.
    curcode = models.CharField(db_column='Curcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    oldvalue = models.DecimalField(db_column='Oldvalue', max_digits=18, decimal_places=2)  # Field name made lowercase.
    curvalue = models.DecimalField(db_column='Curvalue', max_digits=18, decimal_places=2)  # Field name made lowercase.
    diffvalue = models.DecimalField(db_column='Diffvalue', max_digits=18, decimal_places=2)  # Field name made lowercase.
    islock = models.BooleanField(db_column='Islock')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Curhistory'


class MasCurrency(models.Model):
    curcode = models.CharField(db_column='Curcode', primary_key=True, max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    curname = models.CharField(db_column='Curname', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    curvalue = models.DecimalField(db_column='Curvalue', max_digits=18, decimal_places=2)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Currency'


class MasDedheads(models.Model):
    dedcode = models.CharField(db_column='Dedcode', primary_key=True, max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    deddesc = models.CharField(db_column='Deddesc', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Dedheads'


class MasDept(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    deptname = models.CharField(db_column='Deptname', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Dept'


class MasDesignation(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    designame = models.CharField(db_column='Designame', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Designation'


class MasDispensary(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    dispname = models.CharField(db_column='Dispname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Dispensary'


class MasDocuments(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    docname = models.CharField(db_column='Docname', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    doccatg = models.CharField(db_column='Doccatg', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    ispf = models.BooleanField(db_column='Ispf')  # Field name made lowercase.
    pfcode = models.CharField(db_column='Pfcode', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isexpiry = models.BooleanField(db_column='Isexpiry')  # Field name made lowercase.
    alertbefore = models.IntegerField(db_column='Alertbefore')  # Field name made lowercase.
    chkid = models.IntegerField(db_column='ChkID', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Documents'


class MasElgen(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    fromdt = models.DateTimeField(db_column='Fromdt')  # Field name made lowercase.
    todt = models.DateTimeField(db_column='Todt')  # Field name made lowercase.
    elgen = models.BooleanField(db_column='ELgen')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_ELgen'


class MasEarnheads(models.Model):
    salcode = models.CharField(db_column='Salcode', primary_key=True, max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    saldesc = models.CharField(db_column='Saldesc', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    calcby = models.CharField(db_column='Calcby', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    saltype = models.CharField(db_column='Saltype', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    iswo = models.BooleanField(db_column='IsWO')  # Field name made lowercase.
    isbonus = models.BooleanField(db_column='Isbonus')  # Field name made lowercase.
    isnf = models.BooleanField(db_column='IsNF')  # Field name made lowercase.
    isph = models.BooleanField(db_column='IsPH')  # Field name made lowercase.
    isencash = models.BooleanField(db_column='IsEncash')  # Field name made lowercase.
    isgratuity = models.BooleanField(db_column='IsGratuity')  # Field name made lowercase.
    islayoff = models.BooleanField(db_column='IsLayoff')  # Field name made lowercase.
    layoffper = models.DecimalField(db_column='Layoffper', max_digits=18, decimal_places=2)  # Field name made lowercase.
    isot = models.BooleanField(db_column='IsOT')  # Field name made lowercase.
    pfded = models.BooleanField(db_column='PFded')  # Field name made lowercase.
    esided = models.BooleanField(db_column='ESIded')  # Field name made lowercase.
    isproftax = models.BooleanField(db_column='Isproftax')  # Field name made lowercase.
    roff = models.CharField(db_column='Roff', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    isit = models.BooleanField(db_column='IsIT')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Earnheads'


class MasEduclevel(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    educlevel = models.CharField(db_column='Educlevel', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Educlevel'


class MasEmpAdolescent(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    adolescentcertno = models.CharField(db_column='Adolescentcertno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    adolescentcertdt = models.DateTimeField(db_column='Adolescentcertdt')  # Field name made lowercase.
    adolescentissuer = models.CharField(db_column='Adolescentissuer', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    refdoc = models.TextField(db_column='Refdoc', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emp_Adolescent'


class MasEmpAgent(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    agentid = models.IntegerField(db_column='AgentID')  # Field name made lowercase.
    otcamt = models.DecimalField(db_column='OTCamt', max_digits=18, decimal_places=2)  # Field name made lowercase.       
    isreplace = models.BooleanField(db_column='Isreplace')  # Field name made lowercase.
    opdays = models.DecimalField(db_column='Opdays', max_digits=18, decimal_places=2)  # Field name made lowercase.       
    wdays = models.DecimalField(db_column='Wdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    totdays = models.DecimalField(db_column='Totdays', max_digits=19, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.      
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.      
    islock = models.BooleanField(db_column='Islock')  # Field name made lowercase.
    isotc = models.BooleanField(db_column='Isotc')  # Field name made lowercase.
    otcpaid = models.BooleanField(db_column='Otcpaid')  # Field name made lowercase.
    remarks = models.CharField(db_column='Remarks', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    openingamt = models.DecimalField(db_column='Openingamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    creditamt = models.DecimalField(db_column='Creditamt', max_digits=18, decimal_places=2)  # Field name made lowercase. 
    debitamt = models.DecimalField(db_column='Debitamt', max_digits=18, decimal_places=2)  # Field name made lowercase.   
    balamt = models.DecimalField(db_column='Balamt', max_digits=18, decimal_places=2)  # Field name made lowercase.       
    appstatus = models.CharField(db_column='Appstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    aadhaarno = models.CharField(db_column='Aadhaarno', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emp_Agent'


class MasEmpAssociations(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    entrydt = models.DateField(db_column='Entrydt')  # Field name made lowercase.
    expirydt = models.DateField(db_column='Expirydt')  # Field name made lowercase.
    assoname = models.CharField(db_column='Assoname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    membertype = models.CharField(db_column='Membertype', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    feeamt = models.DecimalField(db_column='Feeamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    feefreq = models.CharField(db_column='Feefreq', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    issponcer = models.BooleanField(db_column='Issponcer')  # Field name made lowercase.
    dedcode = models.CharField(db_column='Dedcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emp_Associations'


class MasEmpBankdetails(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    bankid = models.IntegerField(db_column='BankID', blank=True, null=True)  # Field name made lowercase.
    bankcode = models.CharField(db_column='Bankcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    branchcode = models.CharField(db_column='Branchcode', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    bankacno = models.CharField(db_column='Bankacno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    ifscode = models.CharField(db_column='IFScode', max_length=11, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    docname = models.TextField(db_column='Docname', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    appstatus = models.CharField(db_column='Appstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emp_BankDetails'


class MasEmpChklist(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    chklistid = models.IntegerField(db_column='ChklistID')  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=18, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emp_Chklist'


class MasEmpCommunication(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    pplatno = models.CharField(db_column='Pplatno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pstreet = models.CharField(db_column='Pstreet', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ptown = models.CharField(db_column='Ptown', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    plocid = models.IntegerField(db_column='PlocID', blank=True, null=True)  # Field name made lowercase.
    plocname = models.CharField(db_column='Plocname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ptalukname = models.CharField(db_column='Ptalukname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pdistrictname = models.CharField(db_column='Pdistrictname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pstatename = models.CharField(db_column='Pstatename', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pcountryname = models.CharField(db_column='Pcountryname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    nationality = models.CharField(db_column='Nationality', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ppincode = models.CharField(db_column='Ppincode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    nativeps = models.CharField(db_column='Nativeps', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ptelno = models.CharField(db_column='Ptelno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cplatno = models.CharField(db_column='Cplatno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cstreet = models.CharField(db_column='Cstreet', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ctown = models.CharField(db_column='Ctown', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clocid = models.IntegerField(db_column='ClocID', blank=True, null=True)  # Field name made lowercase.
    clocname = models.CharField(db_column='Clocname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ctalukname = models.CharField(db_column='Ctalukname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cdistrictname = models.CharField(db_column='Cdistrictname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cstatename = models.CharField(db_column='Cstatename', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ccountryname = models.CharField(db_column='Ccountryname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ctelno = models.CharField(db_column='Ctelno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cpincode = models.CharField(db_column='Cpincode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pdoc = models.TextField(db_column='Pdoc', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cdoc = models.TextField(db_column='Cdoc', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emp_Communication'


class MasEmpDisability(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    isvisual = models.BooleanField(db_column='Isvisual')  # Field name made lowercase.
    ishearing = models.BooleanField(db_column='Ishearing')  # Field name made lowercase.
    islocomotive = models.BooleanField(db_column='Islocomotive')  # Field name made lowercase.
    disabilityper = models.DecimalField(db_column='DisabilityPer', max_digits=18, decimal_places=2)  # Field name made lowercase.
    disabilitycertno = models.CharField(db_column='DisabilityCertno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    disabilitycertdt = models.DateTimeField(db_column='DisabilityCertdt')  # Field name made lowercase.
    disablityissuer = models.CharField(db_column='Disablityissuer', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    refdoc = models.TextField(db_column='Refdoc', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emp_Disability'


class MasEmpDocuments(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    docid = models.IntegerField(db_column='DocID')  # Field name made lowercase.
    docno = models.CharField(db_column='Docno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    docname = models.TextField(db_column='Docname', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    chkid = models.IntegerField(db_column='ChkID', blank=True, null=True)  # Field name made lowercase.
    expirydt = models.DateField(db_column='Expirydt', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emp_Documents'


class MasEmpEducation(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    starton = models.CharField(db_column='Starton', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    endon = models.CharField(db_column='Endon', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    educname = models.CharField(db_column='Educname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    instituename = models.CharField(db_column='Instituename', max_length=60, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    uniboard = models.CharField(db_column='Uniboard', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    certno = models.CharField(db_column='Certno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    courseduration = models.CharField(db_column='Courseduration', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    marksper = models.DecimalField(db_column='Marksper', max_digits=18, decimal_places=2)  # Field name made lowercase.
    coursestream = models.CharField(db_column='Coursestream', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    docref = models.TextField(db_column='Docref', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    remarks = models.TextField(db_column='Remarks', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=18, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emp_Education'


class MasEmpExperiance(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    emplrname = models.CharField(db_column='Emplrname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    cityname = models.CharField(db_column='Cityname', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    industrytype = models.CharField(db_column='Industrytype', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    starton = models.CharField(db_column='Starton', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    endon = models.CharField(db_column='Endon', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    serviceinmonth = models.IntegerField(db_column='Serviceinmonth')  # Field name made lowercase.
    leftreason = models.CharField(db_column='Leftreason', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lastsalary = models.DecimalField(db_column='Lastsalary', max_digits=18, decimal_places=2)  # Field name made lowercase.
    lastdesig = models.CharField(db_column='Lastdesig', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    relorder = models.BooleanField(db_column='Relorder')  # Field name made lowercase.
    docref = models.TextField(db_column='Docref', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    remarks = models.TextField(db_column='Remarks', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emp_Experiance'


class MasEmpFamilydet(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    relname = models.CharField(db_column='Relname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    reloccupation = models.CharField(db_column='Reloccupation', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    reldob = models.DateField(db_column='Reldob', blank=True, null=True)  # Field name made lowercase.
    relage = models.CharField(db_column='Relage', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    relship = models.CharField(db_column='Relship', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isnominee = models.BooleanField(db_column='Isnominee')  # Field name made lowercase.
    nomineeper = models.DecimalField(db_column='Nomineeper', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ispf = models.BooleanField(db_column='IsPF')  # Field name made lowercase.
    isps = models.BooleanField(db_column='IsPS')  # Field name made lowercase.
    iswages = models.BooleanField(db_column='IsWages')  # Field name made lowercase.
    isgratuity = models.BooleanField(db_column='IsGratuity')  # Field name made lowercase.
    isesi = models.BooleanField(db_column='IsESI')  # Field name made lowercase.
    isminor = models.BooleanField(db_column='Isminor')  # Field name made lowercase.
    gname = models.CharField(db_column='Gname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    gaddr = models.CharField(db_column='Gaddr', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bankacno = models.CharField(db_column='Bankacno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bankcode = models.CharField(db_column='Bankcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    branchcode = models.CharField(db_column='Branchcode', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ifscode = models.CharField(db_column='IFscode', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    aadharno = models.CharField(db_column='Aadharno', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    panno = models.CharField(db_column='Panno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isouremp = models.BooleanField(db_column='Isouremp')  # Field name made lowercase.
    relempno = models.CharField(db_column='Relempno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    relincome = models.DecimalField(db_column='Relincome', max_digits=18, decimal_places=2)  # Field name made lowercase.
    aadhaardoc = models.TextField(db_column='Aadhaardoc', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bankdoc = models.TextField(db_column='Bankdoc', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pandoc = models.TextField(db_column='Pandoc', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isstudy = models.BooleanField(db_column='Isstudy')  # Field name made lowercase.
    institutionname = models.CharField(db_column='Institutionname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    course = models.CharField(db_column='Course', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emp_Familydet'


class MasEmpHostel(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    hostelid = models.IntegerField(db_column='HostelID')  # Field name made lowercase.
    buildingid = models.IntegerField(db_column='BuildingID')  # Field name made lowercase.
    floorid = models.IntegerField(db_column='FloorID')  # Field name made lowercase.
    roomid = models.IntegerField(db_column='RoomID')  # Field name made lowercase.
    cotid = models.IntegerField(db_column='CotID')  # Field name made lowercase.
    gender = models.CharField(db_column='Gender', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    doj = models.DateField(db_column='Doj')  # Field name made lowercase.
    entrydt = models.DateField(db_column='Entrydt')  # Field name made lowercase.
    lstatus = models.BooleanField(db_column='Lstatus')  # Field name made lowercase.
    dol = models.DateField(db_column='Dol', blank=True, null=True)  # Field name made lowercase.
    exitdt = models.DateField(db_column='Exitdt', blank=True, null=True)  # Field name made lowercase.
    hreasonid = models.IntegerField(db_column='HreasonID', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    lastin = models.DateTimeField(db_column='Lastin', blank=True, null=True)  # Field name made lowercase.
    lastout = models.DateTimeField(db_column='Lastout', blank=True, null=True)  # Field name made lowercase.
    remarks = models.CharField(db_column='Remarks', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    canded = models.DecimalField(db_column='Canded', max_digits=18, decimal_places=2)  # Field name made lowercase.
    appstatus = models.CharField(db_column='Appstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emp_Hostel'


class MasEmpLeave(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    lyear = models.IntegerField(db_column='Lyear')  # Field name made lowercase.
    lcode = models.CharField(db_column='Lcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    lopen = models.DecimalField(db_column='Lopen', max_digits=18, decimal_places=2)  # Field name made lowercase.
    lcredit = models.DecimalField(db_column='Lcredit', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    lutil = models.DecimalField(db_column='Lutil', max_digits=18, decimal_places=2)  # Field name made lowercase.
    lncash = models.DecimalField(db_column='Lncash', max_digits=18, decimal_places=2)  # Field name made lowercase.
    lbal = models.DecimalField(db_column='Lbal', max_digits=21, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emp_Leave'


class MasEmpOfficial(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empno = models.CharField(db_column='Empno', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    emptitle = models.CharField(db_column='Emptitle', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empname = models.CharField(db_column='Empname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empphoto = models.TextField(db_column='Empphoto', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    biorefno = models.CharField(db_column='Biorefno', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    punchstatus = models.CharField(db_column='Punchstatus', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    fhflag = models.CharField(db_column='FHflag', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    fhname = models.CharField(db_column='FHname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    busscode = models.CharField(db_column='Busscode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    applno = models.CharField(db_column='ApplNo', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    appldt = models.DateTimeField(db_column='Appldt', blank=True, null=True)  # Field name made lowercase.
    dob = models.DateTimeField(db_column='Dob')  # Field name made lowercase.
    ageondoj = models.CharField(db_column='Ageondoj', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    gender = models.CharField(db_column='Gender', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    capacityid = models.IntegerField(db_column='CapacityID', blank=True, null=True)  # Field name made lowercase.
    deptid = models.IntegerField(db_column='DeptID')  # Field name made lowercase.
    subdeptid = models.IntegerField(db_column='SubdeptID')  # Field name made lowercase.
    desigid = models.IntegerField(db_column='DesigID')  # Field name made lowercase.
    reportsto = models.IntegerField(db_column='Reportsto', blank=True, null=True)  # Field name made lowercase.
    gradeid = models.IntegerField(db_column='GradeID')  # Field name made lowercase.
    sectionid = models.IntegerField(db_column='SectionID')  # Field name made lowercase.
    wrkdivid = models.IntegerField(db_column='WrkdivID')  # Field name made lowercase.
    isoperator = models.BooleanField(db_column='Isoperator')  # Field name made lowercase.
    empcatgid = models.IntegerField(db_column='EmpcatgID')  # Field name made lowercase.
    empsubcatgid = models.IntegerField(db_column='EmpsubcatgID')  # Field name made lowercase.
    f11grpid = models.IntegerField(db_column='F11grpID')  # Field name made lowercase.
    skillid = models.IntegerField(db_column='SkillID')  # Field name made lowercase.
    doj = models.DateTimeField(db_column='Doj')  # Field name made lowercase.
    dol = models.DateTimeField(db_column='Dol', blank=True, null=True)  # Field name made lowercase.
    empstatus = models.CharField(db_column='Empstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    dop = models.DateTimeField(db_column='Dop', blank=True, null=True)  # Field name made lowercase.
    doc = models.DateTimeField(db_column='Doc', blank=True, null=True)  # Field name made lowercase.
    d480 = models.DateTimeField(db_column='D480', blank=True, null=True)  # Field name made lowercase.
    delayconfirm = models.CharField(db_column='Delayconfirm', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    aadhaarno = models.CharField(db_column='Aadhaarno', max_length=16, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    omail = models.CharField(db_column='Omail', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    omobile = models.CharField(db_column='Omobile', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    weekoff = models.CharField(db_column='Weekoff', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    shiftcode = models.CharField(db_column='Shiftcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    srgrpid = models.IntegerField(db_column='SRgrpID')  # Field name made lowercase.
    asrgrpid = models.IntegerField(db_column='ASRgrpID', blank=True, null=True)  # Field name made lowercase.
    auditstatus = models.BooleanField(db_column='Auditstatus')  # Field name made lowercase.
    isphychalange = models.BooleanField(db_column='Isphychalange')  # Field name made lowercase.
    isadolescent = models.BooleanField(db_column='Isadolescent')  # Field name made lowercase.
    isiw = models.BooleanField(db_column='IsIW')  # Field name made lowercase.
    ismigrant = models.BooleanField(db_column='Ismigrant')  # Field name made lowercase.
    lstatus = models.BooleanField(db_column='Lstatus')  # Field name made lowercase.
    lreasonactid = models.IntegerField(db_column='LreasonactID', blank=True, null=True)  # Field name made lowercase.
    lreasonstatid = models.IntegerField(db_column='LreasonstatID', blank=True, null=True)  # Field name made lowercase.
    approvalstatus = models.CharField(db_column='Approvalstatus', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    salaryfix = models.BooleanField(db_column='Salaryfix')  # Field name made lowercase.
    asalaryfix = models.BooleanField(db_column='Asalaryfix')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    orefno = models.CharField(db_column='Orefno', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    adoj = models.DateTimeField(db_column='Adoj', blank=True, null=True)  # Field name made lowercase.
    paddrid = models.IntegerField(db_column='PaddrID', blank=True, null=True)  # Field name made lowercase.
    caddrid = models.IntegerField(db_column='CaddrID', blank=True, null=True)  # Field name made lowercase.
    length = models.IntegerField(db_column='Length')  # Field name made lowercase.
    contenttype = models.CharField(db_column='ContentType', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emp_Official'


class MasEmpPersonal(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    fname = models.CharField(db_column='Fname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mname = models.CharField(db_column='Mname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bgid = models.IntegerField(db_column='BgID', blank=True, null=True)  # Field name made lowercase.
    educid = models.IntegerField(db_column='Educid', blank=True, null=True)  # Field name made lowercase.
    educ = models.CharField(db_column='Educ', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pmobile = models.CharField(db_column='Pmobile', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pemail = models.CharField(db_column='Pemail', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    height = models.DecimalField(db_column='Height', max_digits=18, decimal_places=2)  # Field name made lowercase.
    weight = models.DecimalField(db_column='Weight', max_digits=18, decimal_places=3)  # Field name made lowercase.
    reglion = models.CharField(db_column='Reglion', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    caste = models.CharField(db_column='Caste', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    community = models.CharField(db_column='Community', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    weddt = models.DateTimeField(db_column='Weddt', blank=True, null=True)  # Field name made lowercase.
    emgcontact1 = models.CharField(db_column='Emgcontact1', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    emgcontact2 = models.CharField(db_column='Emgcontact2', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    emgcontact1no = models.CharField(db_column='Emgcontact1no', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    empcontact2no = models.CharField(db_column='Empcontact2no', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    idmark1 = models.CharField(db_column='IDmark1', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    idmark2 = models.CharField(db_column='IDmark2', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mstatusid = models.IntegerField(db_column='MstatusID', blank=True, null=True)  # Field name made lowercase.
    pservice = models.CharField(db_column='Pservice', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    passportno = models.CharField(db_column='PassportNo', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    passportexpdt = models.DateField(db_column='PassportExpdt', blank=True, null=True)  # Field name made lowercase.
    panno = models.CharField(db_column='PANno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    refby1 = models.CharField(db_column='Refby1', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    refby2 = models.CharField(db_column='Refby2', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    refno1 = models.CharField(db_column='Refno1', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    refno2 = models.CharField(db_column='Refno2', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    birthplace = models.CharField(db_column='Birthplace', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mtongue = models.IntegerField(db_column='Mtongue', blank=True, null=True)  # Field name made lowercase.
    langknown = models.CharField(db_column='Langknown', max_length=200, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    langread = models.CharField(db_column='Langread', max_length=200, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    langwrite = models.CharField(db_column='Langwrite', max_length=200, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    langspeak = models.CharField(db_column='Langspeak', max_length=200, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    curctc = models.DecimalField(db_column='CurCTC', max_digits=18, decimal_places=2)  # Field name made lowercase.
    familyincome = models.DecimalField(db_column='Familyincome', max_digits=18, decimal_places=2)  # Field name made lowercase.
    totalincome = models.DecimalField(db_column='Totalincome', max_digits=18, decimal_places=2)  # Field name made lowercase.
    excurricular = models.CharField(db_column='Excurricular', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emp_Personal'


class MasEmpSalary(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    saltempdetid = models.IntegerField(db_column='SaltempdetID', blank=True, null=True)  # Field name made lowercase.
    salcode = models.CharField(db_column='Salcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    islock = models.BooleanField(db_column='Islock')  # Field name made lowercase.
    isalock = models.BooleanField(db_column='Isalock')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=18, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    asalamt = models.DecimalField(db_column='Asalamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    salamt = models.DecimalField(db_column='Salamt', max_digits=18, decimal_places=2)
    wage = models.DecimalField(db_column='Wage', max_digits=18, decimal_places=2)  # Field name made lowercase.
    awage = models.DecimalField(db_column='Awage', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emp_Salary'


class MasEmpSalsettings(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    saltempid = models.IntegerField(db_column='SaltempID')  # Field name made lowercase.
    salbasis = models.CharField(db_column='Salbasis', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    payid = models.IntegerField(db_column='PayID')  # Field name made lowercase.
    curcode = models.CharField(db_column='Curcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    pfstatus = models.BooleanField(db_column='PFstatus')  # Field name made lowercase.
    psstatus = models.BooleanField(db_column='PSstatus')  # Field name made lowercase.
    uanno = models.CharField(db_column='UANno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pfno = models.CharField(db_column='PFno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pfdt = models.DateField(db_column='PFdt', blank=True, null=True)  # Field name made lowercase.
    isheepf = models.BooleanField(db_column='IsHeepf')  # Field name made lowercase.
    isherpf = models.BooleanField(db_column='IsHerpf')  # Field name made lowercase.
    esistatus = models.BooleanField(db_column='ESIstatus')  # Field name made lowercase.
    esino = models.CharField(db_column='ESIno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    esidt = models.DateField(db_column='Esidt', blank=True, null=True)  # Field name made lowercase.
    dispid = models.IntegerField(db_column='DispID', blank=True, null=True)  # Field name made lowercase.
    bankid = models.IntegerField(db_column='BankID', blank=True, null=True)  # Field name made lowercase.
    bankcode = models.CharField(db_column='Bankcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    branchname = models.CharField(db_column='Branchname', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ifscode = models.CharField(db_column='IFScode', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bankacno = models.CharField(db_column='Bankacno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ltamt = models.DecimalField(db_column='LTamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    salamt = models.DecimalField(db_column='Salamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    wage = models.DecimalField(db_column='Wage', max_digits=18, decimal_places=2)  # Field name made lowercase.
    awage = models.DecimalField(db_column='Awage', max_digits=18, decimal_places=2)  # Field name made lowercase.
    asallock = models.BooleanField(db_column='Asallock')  # Field name made lowercase.
    vpf = models.DecimalField(db_column='VPF', max_digits=18, decimal_places=2)  # Field name made lowercase.
    asalamt = models.DecimalField(db_column='Asalamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    isot = models.BooleanField(db_column='IsOT')  # Field name made lowercase.
    isabry = models.BooleanField(db_column='Isabry')  # Field name made lowercase.
    sallock = models.BooleanField(db_column='Sallock')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    eepfcutoff = models.DecimalField(db_column='EEPFcutoff', max_digits=18, decimal_places=2)  # Field name made lowercase.
    erpfcutoff = models.DecimalField(db_column='ERPFcutoff', max_digits=18, decimal_places=2)  # Field name made lowercase.
    erpscutoff = models.DecimalField(db_column='ERPScutoff', max_digits=18, decimal_places=2)  # Field name made lowercase.
    eeesicutoff = models.DecimalField(db_column='EEESIcutoff', max_digits=18, decimal_places=2)  # Field name made lowercase.
    eresicutoff = models.DecimalField(db_column='ERESIcutoff', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emp_Salsettings'



class MasEmpTransport(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    transtype = models.CharField(db_column='Transtype', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    vehid = models.IntegerField(db_column='VehID', blank=True, null=True)  # Field name made lowercase.
    areaid = models.IntegerField(db_column='AreaID', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emp_Transport'


class MasEmpcatg(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empcatg = models.CharField(db_column='Empcatg', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Empcatg'


class MasEmprange(models.Model):
    id = models.IntegerField(db_column='ID', primary_key=True)  # Field name made lowercase.
    age = models.IntegerField(db_column='Age')  # Field name made lowercase.
    slength = models.IntegerField(db_column='Slength')  # Field name made lowercase.
    salary = models.DecimalField(db_column='Salary', max_digits=18, decimal_places=2)  # Field name made lowercase.
    agerange = models.CharField(db_column='Agerange', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    servicerange = models.CharField(db_column='Servicerange', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    salrange = models.CharField(db_column='Salrange', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    lastpresent = models.DateTimeField(db_column='Lastpresent', blank=True, null=True)  # Field name made lowercase.
    leavedays = models.IntegerField(db_column='Leavedays', blank=True, null=True)  # Field name made lowercase.
    leaverange = models.CharField(db_column='Leaverange', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Emprange'


class MasEmpsubcatg(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empsubcatg = models.CharField(db_column='Empsubcatg', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    pot = models.IntegerField(db_column='POT')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    sorder = models.IntegerField(db_column='Sorder')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Empsubcatg'


class MasExitreasonact(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    exitreason = models.CharField(db_column='Exitreason', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Exitreasonact'


class MasExitreasonstat(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    exitreason = models.CharField(db_column='Exitreason', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    pfcode = models.CharField(db_column='PFcode', max_length=2, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Exitreasonstat'


class MasExpenses(models.Model):
    expid = models.AutoField(db_column='ExpID', primary_key=True)  # Field name made lowercase.
    expname = models.CharField(db_column='Expname', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate')  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Expenses'


class MasF11Grp(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    f11code = models.CharField(db_column='F11code', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    f11grpname = models.CharField(db_column='F11grpname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_F11grp'


class MasFinyear(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    finyear = models.CharField(db_column='Finyear', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    sfrom = models.DateTimeField(db_column='Sfrom')  # Field name made lowercase.
    endto = models.DateTimeField(db_column='Endto')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Finyear'


class MasGrade(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    gradename = models.CharField(db_column='Gradename', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Grade'


class MasHbuilding(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    hostelid = models.IntegerField(db_column='HostelID')  # Field name made lowercase.
    buildingname = models.CharField(db_column='Buildingname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    gender = models.CharField(db_column='Gender', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_HBuilding'


class MasHfloor(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    hostelid = models.IntegerField(db_column='HostelID')  # Field name made lowercase.
    buildingid = models.IntegerField(db_column='BuildingID')  # Field name made lowercase.
    floorname = models.CharField(db_column='Floorname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    totalrooms = models.IntegerField(db_column='Totalrooms')  # Field name made lowercase.
    roomstart = models.IntegerField(db_column='Roomstart')  # Field name made lowercase.
    roomend = models.IntegerField(db_column='Roomend')  # Field name made lowercase.
    gender = models.CharField(db_column='Gender', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    roomcapacity = models.IntegerField(db_column='Roomcapacity')  # Field name made lowercase.
    roomtype = models.CharField(db_column='Roomtype', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_HFloor'


class MasHbed(models.Model):
    id = models.IntegerField(db_column='ID', primary_key=True)  # Field name made lowercase.
    hostelid = models.IntegerField(db_column='HostelID')  # Field name made lowercase.
    buildingid = models.IntegerField(db_column='BuildingID')  # Field name made lowercase.
    floorid = models.IntegerField(db_column='FloorID')  # Field name made lowercase.
    roomno = models.IntegerField(db_column='Roomno')  # Field name made lowercase.
    cotno = models.IntegerField(db_column='Cotno')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Hbed'


class MasHexitreason(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    hreasonname = models.CharField(db_column='Hreasonname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Hexitreason'


class MasHolidays(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    hyear = models.IntegerField(db_column='Hyear')  # Field name made lowercase.
    hday = models.DateTimeField(db_column='Hday')  # Field name made lowercase.
    hdaydesc = models.CharField(db_column='Hdaydesc', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isnh = models.BooleanField(db_column='IsNH')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Holidays'


class MasHostel(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    hostelname = models.CharField(db_column='Hostelname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    platno = models.CharField(db_column='Platno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    street = models.CharField(db_column='Street', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    town = models.CharField(db_column='Town', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    locid = models.IntegerField(db_column='LocID', blank=True, null=True)  # Field name made lowercase.
    locname = models.CharField(db_column='Locname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    talukname = models.CharField(db_column='Talukname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    districtname = models.CharField(db_column='Districtname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    statename = models.CharField(db_column='Statename', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    countryname = models.CharField(db_column='Countryname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    telno = models.CharField(db_column='Telno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pincode = models.CharField(db_column='Pincode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    hosteltype = models.CharField(db_column='Hosteltype', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    contactname = models.CharField(db_column='Contactname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    contactno = models.CharField(db_column='Contactno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    contactmail = models.CharField(db_column='Contactmail', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    canded = models.DecimalField(db_column='Canded', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Hostel'


class MasHroom(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    hostelid = models.IntegerField(db_column='HostelID')  # Field name made lowercase.
    buildingid = models.IntegerField(db_column='BuildingID')  # Field name made lowercase.
    floorid = models.IntegerField(db_column='FloorID')  # Field name made lowercase.
    roomno = models.IntegerField(db_column='Roomno')  # Field name made lowercase.
    roomtype = models.CharField(db_column='Roomtype', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    gender = models.CharField(db_column='Gender', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    roomcapacity = models.IntegerField(db_column='Roomcapacity', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Hroom'


class MasHroomtype(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    roomtype = models.CharField(db_column='Roomtype', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Hroomtype'


class MasLanguage(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    langname = models.CharField(db_column='Langname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=18, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Language'


class MasLeave(models.Model):
    lcode = models.CharField(db_column='Lcode', primary_key=True, max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    lname = models.CharField(db_column='Lname', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isph = models.BooleanField(db_column='IsPH')  # Field name made lowercase.
    isnh = models.BooleanField(db_column='IsNH')  # Field name made lowercase.
    maxleave = models.IntegerField(db_column='Maxleave')  # Field name made lowercase.
    isencash = models.BooleanField(db_column='IsEncash')  # Field name made lowercase.
    validdays = models.DecimalField(db_column='Validdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Leave'


class MasLeaverange(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    lfrom = models.IntegerField(db_column='Lfrom')  # Field name made lowercase.
    lto = models.IntegerField(db_column='Lto')  # Field name made lowercase.
    ldesc = models.CharField(db_column='Ldesc', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Leaverange'


class MasLoan(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    loanname = models.CharField(db_column='Loanname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Loan'


class MasLocation(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    locname = models.CharField(db_column='Locname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    talukname = models.CharField(db_column='Talukname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    districtname = models.CharField(db_column='Districtname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    statename = models.CharField(db_column='Statename', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    countryname = models.CharField(db_column='Countryname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    nationality = models.CharField(db_column='Nationality', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pincode = models.CharField(db_column='Pincode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Location'


class MasMaritalstatus(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    mstatus = models.CharField(db_column='Mstatus', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    pfcode = models.CharField(db_column='PFcode', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    esicode = models.CharField(db_column='ESIcode', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Maritalstatus'


class MasMsalgen(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    smonth = models.DateTimeField(db_column='Smonth', blank=True, null=True)  # Field name made lowercase.
    mstart = models.DateTimeField(db_column='Mstart')  # Field name made lowercase.
    mend = models.DateTimeField(db_column='Mend')  # Field name made lowercase.
    smonthid = models.IntegerField(db_column='SmonthID', blank=True, null=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    salarygen = models.BooleanField(db_column='Salarygen')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    paydt = models.DateTimeField(db_column='Paydt', blank=True, null=True)  # Field name made lowercase.
    issuedt = models.DateTimeField(db_column='Issuedt', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Msalgen'


class MasOtpattern(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    otmin = models.IntegerField(db_column='OTmin')  # Field name made lowercase.
    otmax = models.IntegerField(db_column='OTmax')  # Field name made lowercase.
    otval = models.IntegerField(db_column='OTval')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_OTpattern'


class MasOrgLevel(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    orglevel = models.CharField(db_column='Orglevel', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    parentlevel = models.IntegerField(db_column='Parentlevel')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Org_Level'


class MasParam(models.Model):
    plantcode = models.CharField(db_column='Plantcode', primary_key=True, max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    pfcutoff = models.DecimalField(db_column='PFcutoff', max_digits=18, decimal_places=2)  # Field name made lowercase.
    esicutoff = models.DecimalField(db_column='Esicutoff', max_digits=18, decimal_places=2)  # Field name made lowercase.
    dpfcutoff = models.DecimalField(db_column='DPFcutoff', max_digits=18, decimal_places=2)  # Field name made lowercase.
    desicutoff = models.DecimalField(db_column='DEsicutoff', max_digits=18, decimal_places=2)  # Field name made lowercase.
    erpf = models.DecimalField(db_column='ERPF', max_digits=18, decimal_places=2)  # Field name made lowercase.
    erps = models.DecimalField(db_column='ERPS', max_digits=18, decimal_places=2)  # Field name made lowercase.
    eepf = models.DecimalField(db_column='EEPF', max_digits=18, decimal_places=2)  # Field name made lowercase.
    eresi = models.DecimalField(db_column='ERESI', max_digits=18, decimal_places=2)  # Field name made lowercase.
    eeesi = models.DecimalField(db_column='EEESI', max_digits=18, decimal_places=2)  # Field name made lowercase.
    pfadm2 = models.DecimalField(db_column='PFadm2', max_digits=18, decimal_places=2)  # Field name made lowercase.
    pfadm21 = models.DecimalField(db_column='PFadm21', max_digits=18, decimal_places=2)  # Field name made lowercase.
    pfadm22 = models.DecimalField(db_column='PFadm22', max_digits=18, decimal_places=2)  # Field name made lowercase.
    isautoempno = models.BooleanField(db_column='Isautoempno')  # Field name made lowercase.
    empnoformat = models.CharField(db_column='Empnoformat', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    onrollprefix = models.CharField(db_column='Onrollprefix', max_length=2, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    offrollprefix = models.CharField(db_column='Offrollprefix', max_length=2, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isregact = models.BooleanField(db_column='Isregact')  # Field name made lowercase.
    weekstart = models.CharField(db_column='Weekstart', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    monthstart = models.IntegerField(db_column='Monthstart')  # Field name made lowercase.
    autodl = models.IntegerField(db_column='AutoDL')  # Field name made lowercase.
    autotimesync = models.BooleanField(db_column='Autotimesync')  # Field name made lowercase.
    issms = models.BooleanField(db_column='Issms')  # Field name made lowercase.
    eelwf = models.DecimalField(db_column='Eelwf', max_digits=18, decimal_places=2)  # Field name made lowercase.
    erlwf = models.DecimalField(db_column='Erlwf', max_digits=18, decimal_places=2)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    actshiftcalc = models.CharField(db_column='Actshiftcalc', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    lopdays = models.IntegerField(db_column='Lopdays')  # Field name made lowercase.
    otcalc = models.CharField(db_column='OTcalc', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bot = models.BooleanField(db_column='BOT')  # Field name made lowercase.
    srdate = models.DateTimeField(db_column='SRdate', blank=True, null=True)  # Field name made lowercase.
    nsron = models.DateTimeField(db_column='Nsron', blank=True, null=True)  # Field name made lowercase.
    nhinel = models.BooleanField(db_column='NHinEL', blank=True, null=True)  # Field name made lowercase.
    bnsstartdt = models.DateTimeField(db_column='Bnsstartdt', blank=True, null=True)  # Field name made lowercase.
    extrate = models.DecimalField(db_column='Extrate', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    lalimit = models.TimeField(db_column='Lalimit', blank=True, null=True)  # Field name made lowercase.
    maxper = models.IntegerField(db_column='Maxper')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Param'


class MasPaymode(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    paymode = models.CharField(db_column='Paymode', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Paymode'


class MasPlant(models.Model):
    plantcode = models.CharField(db_column='Plantcode', primary_key=True, max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    busscode = models.ForeignKey(MasBusiness, models.DO_NOTHING, db_column='Busscode')  # Field name made lowercase.
    plantname = models.CharField(db_column='Plantname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    plotno = models.CharField(db_column='Plotno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    streetname = models.CharField(db_column='Streetname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    townname = models.CharField(db_column='Townname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    locid = models.IntegerField(db_column='LocID', blank=True, null=True)  # Field name made lowercase.
    locname = models.CharField(db_column='Locname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    talukname = models.CharField(db_column='Talukname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    districtname = models.CharField(db_column='Districtname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    statename = models.CharField(db_column='Statename', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    countryname = models.CharField(db_column='Countryname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pincode = models.CharField(db_column='Pincode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    telno = models.CharField(db_column='Telno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    faxno = models.CharField(db_column='Faxno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    website = models.CharField(db_column='Website', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    licenseno = models.CharField(db_column='Licenseno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    licensedt = models.DateField(db_column='Licensedt', blank=True, null=True)  # Field name made lowercase.
    lbtno = models.CharField(db_column='Lbtno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lbtdt = models.DateField(db_column='Lbtdt', blank=True, null=True)  # Field name made lowercase.
    cinno = models.CharField(db_column='Cinno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    gstno = models.CharField(db_column='Gstno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    texcommno = models.CharField(db_column='Texcommno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    texcommdt = models.DateField(db_column='Texcommdt', blank=True, null=True)  # Field name made lowercase.
    aepcregno = models.CharField(db_column='Aepcregno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    aepcregdt = models.DateField(db_column='Aepcregdt', blank=True, null=True)  # Field name made lowercase.
    pfcode = models.CharField(db_column='PFcode', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    esicode = models.CharField(db_column='ESIcode', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    rbicode = models.CharField(db_column='RBIcode', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    adcode = models.CharField(db_column='ADcode', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    iecode = models.CharField(db_column='IEcode', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    iecodedt = models.DateField(db_column='IEcodedt', blank=True, null=True)  # Field name made lowercase.
    panno = models.CharField(db_column='Panno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    staxno = models.CharField(db_column='Staxno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    staxdt = models.DateField(db_column='Staxdt', blank=True, null=True)  # Field name made lowercase.
    dcurcode = models.CharField(db_column='Dcurcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    logo = models.TextField(db_column='Logo', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    idcardtemplate = models.TextField(db_column='IDCardTemplate', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    signature = models.TextField(db_column='Signature', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    natureofbusiness = models.CharField(db_column='Natureofbusiness', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bussinesslocation = models.CharField(db_column='Bussinesslocation', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    emppath = models.CharField(db_column='Emppath', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Plant'


class MasPlantContact(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    contactname = models.CharField(db_column='Contactname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    omobile = models.CharField(db_column='Omobile', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pmobile = models.CharField(db_column='Pmobile', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    oemail = models.CharField(db_column='Oemail', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pemail = models.CharField(db_column='Pemail', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    plotno = models.CharField(db_column='Plotno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    streetname = models.CharField(db_column='Streetname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    townname = models.CharField(db_column='Townname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    locid = models.IntegerField(db_column='LocID', blank=True, null=True)  # Field name made lowercase.
    locname = models.CharField(db_column='Locname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    talukname = models.CharField(db_column='Talukname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    districtname = models.CharField(db_column='Districtname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    statename = models.CharField(db_column='Statename', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    countryname = models.CharField(db_column='Countryname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pincode = models.CharField(db_column='Pincode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    contacttype = models.CharField(db_column='Contacttype', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Plant_Contact'


class MasPlantbank(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    bankid = models.IntegerField(db_column='BankID')  # Field name made lowercase.
    bankcode = models.CharField(db_column='Bankcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    bankacno = models.CharField(db_column='Bankacno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    bankbranch = models.CharField(db_column='Bankbranch', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    ifscode = models.CharField(db_column='IFScode', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isdefault = models.BooleanField(db_column='Isdefault')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Plantbank'


class MasPlantcapacity(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    deptid = models.IntegerField(db_column='DeptID')  # Field name made lowercase.
    sdeptid = models.IntegerField(db_column='SdeptID')  # Field name made lowercase.
    desigid = models.IntegerField(db_column='DesigID')  # Field name made lowercase.
    isoperator = models.BooleanField(db_column='Isoperator')  # Field name made lowercase.
    manreq = models.IntegerField(db_column='Manreq')  # Field name made lowercase.
    allowper = models.DecimalField(db_column='Allowper', max_digits=18, decimal_places=2)  # Field name made lowercase.    
    abreq = models.IntegerField(db_column='Abreq')  # Field name made lowercase.
    totreq = models.IntegerField(db_column='Totreq')  # Field name made lowercase.
    minwage = models.DecimalField(db_column='Minwage', max_digits=18, decimal_places=2)  # Field name made lowercase.      
    maxwage = models.DecimalField(db_column='Maxwage', max_digits=18, decimal_places=2)  # Field name made lowercase.      
    tallow = models.DecimalField(db_column='Tallow', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    attnincid = models.IntegerField(db_column='AttnincID', blank=True, null=True)  # Field name made lowercase.
    islaed = models.BooleanField(db_column='IsLaed', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.       
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.       
    empcatgid = models.IntegerField(db_column='EmpcatgID', blank=True, null=True)  # Field name made lowercase.
    saltempid = models.IntegerField(db_column='SaltempID', blank=True, null=True)  # Field name made lowercase.
    hodid = models.IntegerField(db_column='HODid', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Plantcapacity'

class MasPlantcapacitybyshift(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    capacityid = models.IntegerField(db_column='CapacityID')  # Field name made lowercase.
    shiftcode = models.CharField(db_column='Shiftcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    manreq = models.IntegerField(db_column='Manreq')  # Field name made lowercase.
    allowper = models.DecimalField(db_column='Allowper', max_digits=18, decimal_places=2)  # Field name made lowercase.
    abreq = models.IntegerField(db_column='Abreq')  # Field name made lowercase.
    totreq = models.IntegerField(db_column='Totreq')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Plantcapacitybyshift'


class MasPlantleave(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    lcode = models.CharField(db_column='Lcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    lname = models.CharField(db_column='Lname', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isnh = models.BooleanField(db_column='IsNH')  # Field name made lowercase.
    isph = models.BooleanField(db_column='IsPH')  # Field name made lowercase.
    maxleave = models.IntegerField(db_column='Maxleave')  # Field name made lowercase.
    isencash = models.BooleanField(db_column='IsEncash')  # Field name made lowercase.
    validdays = models.DecimalField(db_column='Validdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Plantleave'


class MasPlantsection(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    sectionid = models.IntegerField(db_column='SectionID')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Plantsection'


class MasPlantshift(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    shiftcode = models.CharField(db_column='Shiftcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    shiftname = models.CharField(db_column='Shiftname', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    earlystart = models.TimeField(db_column='Earlystart', blank=True, null=True)  # Field name made lowercase.
    shiftstart = models.TimeField(db_column='Shiftstart', blank=True, null=True)  # Field name made lowercase.
    t1start = models.TimeField(db_column='T1start', blank=True, null=True)  # Field name made lowercase.
    t1end = models.TimeField(db_column='T1end', blank=True, null=True)  # Field name made lowercase.
    lstart = models.TimeField(db_column='Lstart', blank=True, null=True)  # Field name made lowercase.
    lend = models.TimeField(db_column='Lend', blank=True, null=True)  # Field name made lowercase.
    t2start = models.TimeField(db_column='T2start', blank=True, null=True)  # Field name made lowercase.
    t2end = models.TimeField(db_column='T2end', blank=True, null=True)  # Field name made lowercase.
    shiftend = models.TimeField(db_column='Shiftend', blank=True, null=True)  # Field name made lowercase.
    ingr = models.IntegerField(db_column='Ingr', blank=True, null=True)  # Field name made lowercase.
    outgr = models.IntegerField(db_column='Outgr', blank=True, null=True)  # Field name made lowercase.
    otstart = models.TimeField(db_column='OTstart', blank=True, null=True)  # Field name made lowercase.
    otend = models.TimeField(db_column='OTend', blank=True, null=True)  # Field name made lowercase.
    isprevday = models.BooleanField(db_column='Isprevday')  # Field name made lowercase.
    isearlyot = models.BooleanField(db_column='IsearlyOT', blank=True, null=True)  # Field name made lowercase.
    maxot = models.TimeField(db_column='MaxOT', blank=True, null=True)  # Field name made lowercase.
    validbreaks = models.BooleanField(db_column='Validbreaks', blank=True, null=True)  # Field name made lowercase.
    isauto = models.BooleanField(db_column='Isauto', blank=True, null=True)  # Field name made lowercase.
    autotimebreaks = models.BooleanField(db_column='Autotimebreaks', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    astart = models.DateTimeField(db_column='Astart', blank=True, null=True)  # Field name made lowercase.
    aend = models.DateTimeField(db_column='Aend', blank=True, null=True)  # Field name made lowercase.
    aastart = models.DateTimeField(db_column='Aastart', blank=True, null=True)  # Field name made lowercase.
    aotstart = models.DateTimeField(db_column='Aotstart', blank=True, null=True)  # Field name made lowercase.
    aaend = models.DateTimeField(db_column='Aaend', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Plantshift'


class MasPlantshiftrelaydetails(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    srgrpid = models.IntegerField(db_column='SrgrpID')  # Field name made lowercase.
    fromshift = models.CharField(db_column='Fromshift', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    toshift = models.CharField(db_column='Toshift', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Plantshiftrelaydetails'


class MasPlantshiftrelaygrp(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    shiftrelaygrp = models.CharField(db_column='Shiftrelaygrp', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Plantshiftrelaygrp'


class MasPlanttmtm(models.Model):
    plantcode = models.CharField(db_column='Plantcode', primary_key=True, max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    busscode = models.CharField(db_column='Busscode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    plantname = models.CharField(db_column='Plantname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    plotno = models.CharField(db_column='Plotno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    streetname = models.CharField(db_column='Streetname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    townname = models.CharField(db_column='Townname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    locid = models.IntegerField(db_column='LocID', blank=True, null=True)  # Field name made lowercase.
    locname = models.CharField(db_column='Locname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    talukname = models.CharField(db_column='Talukname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    districtname = models.CharField(db_column='Districtname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    statename = models.CharField(db_column='Statename', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    countryname = models.CharField(db_column='Countryname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pincode = models.CharField(db_column='Pincode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    telno = models.CharField(db_column='Telno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    faxno = models.CharField(db_column='Faxno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    website = models.CharField(db_column='Website', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    licenseno = models.CharField(db_column='Licenseno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    licensedt = models.DateField(db_column='Licensedt', blank=True, null=True)  # Field name made lowercase.
    lbtno = models.CharField(db_column='Lbtno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lbtdt = models.DateField(db_column='Lbtdt', blank=True, null=True)  # Field name made lowercase.
    cinno = models.CharField(db_column='Cinno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    gstno = models.CharField(db_column='Gstno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    texcommno = models.CharField(db_column='Texcommno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    texcommdt = models.DateField(db_column='Texcommdt', blank=True, null=True)  # Field name made lowercase.
    aepcregno = models.CharField(db_column='Aepcregno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    aepcregdt = models.DateField(db_column='Aepcregdt', blank=True, null=True)  # Field name made lowercase.
    pfcode = models.CharField(db_column='PFcode', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    esicode = models.CharField(db_column='ESIcode', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    rbicode = models.CharField(db_column='RBIcode', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    adcode = models.CharField(db_column='ADcode', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    iecode = models.CharField(db_column='IEcode', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    iecodedt = models.DateField(db_column='IEcodedt', blank=True, null=True)  # Field name made lowercase.
    panno = models.CharField(db_column='Panno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    staxno = models.CharField(db_column='Staxno', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    staxdt = models.DateField(db_column='Staxdt', blank=True, null=True)  # Field name made lowercase.
    dcurcode = models.CharField(db_column='Dcurcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    logo = models.TextField(db_column='Logo', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    idcardtemplate = models.TextField(db_column='IDCardTemplate', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    signature = models.TextField(db_column='Signature', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    natureofbusiness = models.CharField(db_column='Natureofbusiness', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bussinesslocation = models.CharField(db_column='Bussinesslocation', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Planttmtm'


class MasProftax(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    fromamt = models.DecimalField(db_column='Fromamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    toamt = models.DecimalField(db_column='Toamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    proftaxamt = models.DecimalField(db_column='Proftaxamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Proftax'


class MasSalrange(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    salrange = models.CharField(db_column='Salrange', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    salfrom = models.DecimalField(db_column='Salfrom', max_digits=18, decimal_places=2)  # Field name made lowercase.
    salto = models.DecimalField(db_column='Salto', max_digits=18, decimal_places=2)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Salrange'


class MasSalranged(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    salrange = models.CharField(db_column='Salrange', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    salfrom = models.IntegerField(db_column='Salfrom')  # Field name made lowercase.
    salto = models.IntegerField(db_column='Salto')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Salranged'


class MasSaltemp(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    saltmpname = models.CharField(db_column='Saltmpname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Saltemp'


class MasSaltempdetail(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    saltempid = models.IntegerField(db_column='SaltempID')  # Field name made lowercase.
    salcode = models.CharField(db_column='Salcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    saldesc = models.CharField(db_column='Saldesc', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    calcby = models.CharField(db_column='Calcby', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    saltype = models.CharField(db_column='Saltype', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    salper = models.DecimalField(db_column='Salper', max_digits=18, decimal_places=2)  # Field name made lowercase.
    iswo = models.BooleanField(db_column='IsWO')  # Field name made lowercase.
    isbonus = models.BooleanField(db_column='Isbonus')  # Field name made lowercase.
    isnf = models.BooleanField(db_column='IsNF')  # Field name made lowercase.
    isph = models.BooleanField(db_column='IsPH')  # Field name made lowercase.
    isencash = models.BooleanField(db_column='IsEncash')  # Field name made lowercase.
    isgratuity = models.BooleanField(db_column='IsGratuity')  # Field name made lowercase.
    islayoff = models.BooleanField(db_column='IsLayoff')  # Field name made lowercase.
    layoffper = models.DecimalField(db_column='Layoffper', max_digits=18, decimal_places=2)  # Field name made lowercase.
    isot = models.BooleanField(db_column='IsOT')  # Field name made lowercase.
    pfded = models.BooleanField(db_column='PFded')  # Field name made lowercase.
    esided = models.BooleanField(db_column='ESIded')  # Field name made lowercase.
    isproftax = models.BooleanField(db_column='Isproftax')  # Field name made lowercase.
    roff = models.CharField(db_column='Roff', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    isit = models.BooleanField(db_column='IsIT')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Saltempdetail'


class MasSection(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    sectionname = models.CharField(db_column='Sectionname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Section'


class MasServicerange(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    srvrange = models.CharField(db_column='Srvrange', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    srvfrom = models.IntegerField(db_column='Srvfrom')  # Field name made lowercase.
    srvto = models.IntegerField(db_column='Srvto')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Servicerange'


class MasShift(models.Model):
    shiftcode = models.CharField(db_column='Shiftcode', primary_key=True, max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    shiftname = models.CharField(db_column='Shiftname', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Shift'


class MasSkilllevel(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    skilllevel = models.CharField(db_column='Skilllevel', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Skilllevel'


class MasSmonth(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    mstart = models.DateTimeField(db_column='Mstart')  # Field name made lowercase.
    mend = models.DateTimeField(db_column='Mend')  # Field name made lowercase.
    smonth = models.DateTimeField(db_column='Smonth', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Smonth'


class MasSubdept(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    subdeptname = models.CharField(db_column='Subdeptname', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Subdept'


class MasTraining(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    trainingname = models.CharField(db_column='Trainingname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Training'


class MasUser(models.Model):
    userid = models.AutoField(db_column='Userid', primary_key=True)  # Field name made lowercase.
    loginname = models.CharField(db_column='Loginname', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    dispname = models.CharField(db_column='Dispname', max_length=40, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    usertype = models.CharField(db_column='Usertype', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    userpasswd = models.CharField(db_column='Userpasswd', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    password1 = models.CharField(db_column='Password1', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    usergrpcode = models.CharField(db_column='Usergrpcode', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID', blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mobile = models.CharField(db_column='Mobile', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    dbusscode = models.CharField(db_column='DBusscode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    dplantcode = models.CharField(db_column='DPlantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    dwrkdivid = models.IntegerField(db_column='DwrkdivID', blank=True, null=True)  # Field name made lowercase.
    lastlogindate = models.DateTimeField(db_column='Lastlogindate', blank=True, null=True)  # Field name made lowercase.
    activeon = models.DateTimeField(db_column='Activeon', blank=True, null=True)  # Field name made lowercase.
    deactivateon = models.DateTimeField(db_column='Deactivateon', blank=True, null=True)  # Field name made lowercase.
    deactivereason = models.DateTimeField(db_column='Deactivereason', blank=True, null=True)  # Field name made lowercase.
    isapprover = models.BooleanField(db_column='Isapprover')  # Field name made lowercase.
    appemail = models.CharField(db_column='Appemail', max_length=60, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    orglevel = models.IntegerField(db_column='Orglevel', blank=True, null=True)  # Field name made lowercase.
    parentlevel = models.IntegerField(db_column='Parentlevel', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_User'


class MasUserinfo(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    mcno = models.IntegerField(db_column='Mcno')  # Field name made lowercase.
    enrollno = models.CharField(db_column='Enrollno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    sname = models.CharField(db_column='Sname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    spassword = models.CharField(db_column='Spassword', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    iprivilege = models.IntegerField(db_column='Iprivilege', blank=True, null=True)  # Field name made lowercase.
    benabled = models.BooleanField(db_column='Benabled')  # Field name made lowercase.
    cardno = models.CharField(db_column='Cardno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_UserInfo'


class MasUsertype(models.Model):
    usertypeid = models.AutoField(db_column='UserTypeId', primary_key=True)  # Field name made lowercase.
    usertype = models.CharField(db_column='UserType', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='IsActive')  # Field name made lowercase.
    createdby = models.IntegerField(db_column='Createdby', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.IntegerField(db_column='Updatedby', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_UserType'


class MasUserbak(models.Model):
    userid = models.AutoField(db_column='Userid', primary_key=True)  # Field name made lowercase.
    loginname = models.CharField(db_column='Loginname', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    dispname = models.CharField(db_column='Dispname', max_length=40, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    usertype = models.CharField(db_column='Usertype', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    userpasswd = models.CharField(db_column='Userpasswd', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    password1 = models.CharField(db_column='Password1', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    groupid = models.CharField(db_column='GroupID', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    usergrpcode = models.CharField(db_column='Usergrpcode', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID', blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mobile = models.CharField(db_column='Mobile', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    dbusscode = models.CharField(db_column='DBusscode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    dplantcode = models.CharField(db_column='DPlantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    dwrkdivid = models.IntegerField(db_column='DwrkdivID', blank=True, null=True)  # Field name made lowercase.
    lastlogindate = models.DateTimeField(db_column='Lastlogindate', blank=True, null=True)  # Field name made lowercase.
    activeon = models.DateTimeField(db_column='Activeon', blank=True, null=True)  # Field name made lowercase.
    deactivateon = models.DateTimeField(db_column='Deactivateon', blank=True, null=True)  # Field name made lowercase.
    deactivereason = models.CharField(db_column='Deactivereason', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isapprover = models.BooleanField(db_column='Isapprover')  # Field name made lowercase.
    appemail = models.CharField(db_column='Appemail', max_length=60, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    orglevel = models.IntegerField(db_column='Orglevel', blank=True, null=True)  # Field name made lowercase.
    parentlevel = models.IntegerField(db_column='Parentlevel', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Userbak'


class MasUserplant(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    userid = models.IntegerField(db_column='UserID')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isdefault = models.BooleanField(db_column='Isdefault')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Userplant'


class MasVehroute(models.Model):
    vehrouteid = models.AutoField(db_column='VehrouteID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    routename = models.CharField(db_column='Routename', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    routedesc = models.TextField(db_column='Routedesc', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    vehtypeid = models.IntegerField(db_column='VehtypeID', blank=True, null=True)  # Field name made lowercase.
    vehno = models.CharField(db_column='Vehno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Vehroute'


class MasVehtype(models.Model):
    vehtypeid = models.AutoField(db_column='VehtypeID', primary_key=True)  # Field name made lowercase.
    vehtypename = models.CharField(db_column='Vehtypename', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Vehtype'


class MasWeek(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    weekstart = models.DateTimeField(db_column='Weekstart')  # Field name made lowercase.
    weekend = models.DateTimeField(db_column='Weekend')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Week'


class MasWrkdivision(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    wrkdivname = models.CharField(db_column='Wrkdivname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Wrkdivision'


class MasWsalgen(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    weekstart = models.DateTimeField(db_column='Weekstart')  # Field name made lowercase.
    weekend = models.DateTimeField(db_column='Weekend')  # Field name made lowercase.
    weekid = models.IntegerField(db_column='WeekID', blank=True, null=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    salarygen = models.BooleanField(db_column='Salarygen')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    paydt = models.DateTimeField(db_column='Paydt', blank=True, null=True)  # Field name made lowercase.
    issuedt = models.DateTimeField(db_column='Issuedt', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_Wsalgen'


class MasReasons(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    reason = models.CharField(max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Mas_reasons'


class Mcmas(models.Model):
    mcid = models.IntegerField(db_column='McID', primary_key=True)  # Field name made lowercase.
    unitcode = models.CharField(db_column='Unitcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    mcip = models.CharField(db_column='McIP', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    mctype = models.CharField(db_column='Mctype', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    astatus = models.BooleanField(db_column='Astatus')  # Field name made lowercase.
    attnfor = models.CharField(db_column='Attnfor', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isot = models.BooleanField(db_column='IsOT')  # Field name made lowercase.
    devlocation = models.CharField(db_column='Devlocation', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isattn = models.BooleanField(db_column='Isattn')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mcmas'


class Rawdataunitogtn(models.Model):
    oldplant = models.CharField(db_column='OldPlant', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    oldempno = models.CharField(db_column='OldEmpno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    newplant = models.CharField(db_column='NewPlant', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    newempno = models.CharField(db_column='NewEmpno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'RawdataUNItoGTN'


class Rdata(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    eno = models.CharField(db_column='Eno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    date = models.DateField(db_column='Date')  # Field name made lowercase.
    mcid = models.CharField(db_column='Mcid', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tmmn = models.IntegerField(db_column='Tmmn', blank=True, null=True)  # Field name made lowercase.
    logdatetime = models.DateTimeField(db_column='Logdatetime')  # Field name made lowercase.
    flag = models.CharField(db_column='Flag', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    empstatus = models.CharField(db_column='Empstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    movementlogs = models.TextField(db_column='Movementlogs', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Rdata'


class Rdata1(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    eno = models.CharField(db_column='Eno', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    date = models.DateField(db_column='Date')  # Field name made lowercase.
    mcid = models.IntegerField(db_column='McID')  # Field name made lowercase.
    tmmn = models.IntegerField(db_column='Tmmn', blank=True, null=True)  # Field name made lowercase.
    flag = models.IntegerField(db_column='Flag', blank=True, null=True)  # Field name made lowercase.
    logdatetime = models.DateTimeField(db_column='Logdatetime', blank=True, null=True)  # Field name made lowercase.
    empstatus = models.CharField(db_column='Empstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    movementlogs = models.TextField(db_column='Movementlogs', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Rdata1'


class Rdata2(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    eno = models.CharField(db_column='Eno', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    date = models.DateField(db_column='Date')  # Field name made lowercase.
    mcid = models.IntegerField(db_column='McID')  # Field name made lowercase.
    tmmn = models.IntegerField(db_column='Tmmn', blank=True, null=True)  # Field name made lowercase.
    flag = models.IntegerField(db_column='Flag', blank=True, null=True)  # Field name made lowercase.
    logdatetime = models.DateTimeField(db_column='Logdatetime', blank=True, null=True)  # Field name made lowercase.
    empstatus = models.CharField(db_column='Empstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    movementlogs = models.TextField(db_column='Movementlogs', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Rdata2'




class Roles(models.Model):
    roleid = models.AutoField(db_column='RoleID', primary_key=True)  # Field name made lowercase.
    rolename = models.CharField(db_column='RoleName', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Roles'


class Settings(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    tablename = models.CharField(db_column='Tablename', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    field = models.CharField(db_column='Field', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    label = models.CharField(db_column='Label', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    visible = models.SmallIntegerField(db_column='Visible')  # Field name made lowercase.
    readonly = models.SmallIntegerField(db_column='Readonly')  # Field name made lowercase.
    required = models.SmallIntegerField(db_column='Required')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Settings'


class Tbns(models.Model):
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    m1days = models.DecimalField(db_column='M1days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m1amt = models.DecimalField(db_column='M1amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m2days = models.DecimalField(db_column='M2days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m2amt = models.DecimalField(db_column='M2amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m3days = models.DecimalField(db_column='M3days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m3amt = models.DecimalField(db_column='M3amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m4days = models.DecimalField(db_column='M4days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m4amt = models.DecimalField(db_column='M4amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m5days = models.DecimalField(db_column='M5days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m5amt = models.DecimalField(db_column='M5amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m6days = models.DecimalField(db_column='M6days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m6amt = models.DecimalField(db_column='M6amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m7days = models.DecimalField(db_column='M7days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m7amt = models.DecimalField(db_column='M7amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m8days = models.DecimalField(db_column='M8days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m8amt = models.DecimalField(db_column='M8amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m9days = models.DecimalField(db_column='M9days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m9amt = models.DecimalField(db_column='M9amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m10days = models.DecimalField(db_column='M10days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m10amt = models.DecimalField(db_column='M10amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m11days = models.DecimalField(db_column='M11days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m11amt = models.DecimalField(db_column='M11amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m12days = models.DecimalField(db_column='M12days', max_digits=18, decimal_places=2)  # Field name made lowercase.
    m12amt = models.DecimalField(db_column='M12amt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oldno = models.CharField(db_column='Oldno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tbns'


class Tded(models.Model):
    wstart = models.DateTimeField(db_column='Wstart')  # Field name made lowercase.
    wend = models.DateTimeField(db_column='Wend')  # Field name made lowercase.
    empno = models.CharField(db_column='Empno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    saladv = models.DecimalField(db_column='Saladv', max_digits=18, decimal_places=2)  # Field name made lowercase.
    lwf = models.DecimalField(db_column='LWF', max_digits=18, decimal_places=2)  # Field name made lowercase.
    canteen = models.DecimalField(db_column='Canteen', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tded'


class Temp1516(models.Model):
    empid = models.IntegerField(db_column='Empid', blank=True, null=True)  # Field name made lowercase.
    empno = models.CharField(db_column='Empno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    attndt = models.DateTimeField(db_column='Attndt', blank=True, null=True)  # Field name made lowercase.
    attn = models.CharField(db_column='Attn', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Temp1516'


class Tempbankupdate(models.Model):
    empid = models.IntegerField(db_column='Empid', blank=True, null=True)  # Field name made lowercase.
    empno = models.CharField(db_column='Empno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bankaccno = models.CharField(db_column='Bankaccno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ifscode = models.CharField(db_column='IFSCode', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TempBankUpdate'


class Tempbankded(models.Model):
    empid = models.IntegerField(db_column='Empid', blank=True, null=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    weekstart = models.DateTimeField(db_column='Weekstart', blank=True, null=True)  # Field name made lowercase.
    amt = models.DecimalField(db_column='Amt', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TempBankded'


class Tempbioref(models.Model):
    biorefno = models.CharField(db_column='Biorefno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TempBioref'


class Tempbloodidupdate(models.Model):
    oldplant = models.CharField(db_column='OldPlant', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    oldempno = models.CharField(db_column='OldEmpno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    newplant = models.CharField(db_column='NewPlant', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    newempno = models.CharField(db_column='NewEmpno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    newempid = models.IntegerField(db_column='NewEmpid', blank=True, null=True)  # Field name made lowercase.
    bloodid = models.IntegerField(db_column='Bloodid', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TempBloodidupdate'


class Tempcontectnoupdate(models.Model):
    empid = models.IntegerField(db_column='Empid', blank=True, null=True)  # Field name made lowercase.
    contectno = models.CharField(db_column='Contectno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TempContectnoupdate'


class Templeaveupdate(models.Model):
    empid = models.IntegerField(db_column='Empid', blank=True, null=True)  # Field name made lowercase.
    empno = models.CharField(db_column='Empno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mstart = models.DateTimeField(db_column='Mstart', blank=True, null=True)  # Field name made lowercase.
    clop = models.DecimalField(db_column='CLop', max_digits=18, decimal_places=2)  # Field name made lowercase.
    clut = models.DecimalField(db_column='CLut', max_digits=18, decimal_places=2)  # Field name made lowercase.
    clclo = models.DecimalField(db_column='CLclo', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TempLeaveupdate'


class Templeftupdate(models.Model):
    empid = models.IntegerField(db_column='Empid', blank=True, null=True)  # Field name made lowercase.
    empno = models.CharField(db_column='Empno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    dol = models.DateField(db_column='Dol', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TempLeftupdate'


class Tempmaintain(models.Model):
    empid = models.IntegerField(db_column='Empid', blank=True, null=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    weekstart = models.DateTimeField(db_column='Weekstart', blank=True, null=True)  # Field name made lowercase.
    amt = models.DecimalField(db_column='Amt', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TempMaintain'


class Temppfesistatusupdate(models.Model):
    empid = models.IntegerField(db_column='EmpID', blank=True, null=True)  # Field name made lowercase.
    pfstatus = models.BooleanField(db_column='PFstatus', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TempPFESIStatusUpdate'


class Tempshiftschedule(models.Model):
    empid = models.IntegerField(db_column='Empid', blank=True, null=True)  # Field name made lowercase.
    empno = models.CharField(db_column='Empno', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    smonth = models.DateTimeField(db_column='Smonth', blank=True, null=True)  # Field name made lowercase.
    d01 = models.CharField(db_column='D01', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d02 = models.CharField(db_column='D02', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d03 = models.CharField(db_column='D03', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d04 = models.CharField(db_column='D04', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d05 = models.CharField(db_column='D05', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d06 = models.CharField(db_column='D06', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d07 = models.CharField(db_column='D07', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d08 = models.CharField(db_column='D08', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d09 = models.CharField(db_column='D09', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d10 = models.CharField(db_column='D10', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d11 = models.CharField(db_column='D11', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d12 = models.CharField(db_column='D12', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d13 = models.CharField(db_column='D13', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d14 = models.CharField(db_column='D14', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d15 = models.CharField(db_column='D15', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d16 = models.CharField(db_column='D16', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d17 = models.CharField(db_column='D17', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d18 = models.CharField(db_column='D18', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d19 = models.CharField(db_column='D19', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d20 = models.CharField(db_column='D20', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d21 = models.CharField(db_column='D21', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d22 = models.CharField(db_column='D22', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d23 = models.CharField(db_column='D23', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d24 = models.CharField(db_column='D24', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d25 = models.CharField(db_column='D25', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d26 = models.CharField(db_column='D26', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d27 = models.CharField(db_column='D27', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d28 = models.CharField(db_column='D28', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d29 = models.CharField(db_column='D29', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d30 = models.CharField(db_column='D30', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    d31 = models.CharField(db_column='D31', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TempShiftschedule'


class Tempxcan(models.Model):
    empid = models.IntegerField(db_column='Empid', blank=True, null=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    weekstart = models.DateTimeField(db_column='Weekstart', blank=True, null=True)  # Field name made lowercase.
    amt = models.DecimalField(db_column='Amt', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TempXcan'


class TempAttn(models.Model):
    empid = models.IntegerField(db_column='EmpID', primary_key=True)  # Field name made lowercase.
    biorefno = models.CharField(db_column='Biorefno', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    attndt = models.DateTimeField(db_column='Attndt')  # Field name made lowercase.
    shiftcode = models.CharField(db_column='Shiftcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    earlystart = models.DateTimeField(db_column='Earlystart', blank=True, null=True)  # Field name made lowercase.
    shiftstart = models.DateTimeField(db_column='Shiftstart', blank=True, null=True)  # Field name made lowercase.
    chkin = models.DateTimeField(db_column='Chkin', blank=True, null=True)  # Field name made lowercase.
    attn = models.CharField(db_column='Attn', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    la = models.IntegerField(db_column='La')  # Field name made lowercase.
    lastout = models.DateTimeField(db_column='Lastout', blank=True, null=True)  # Field name made lowercase.
    logcount = models.IntegerField(db_column='Logcount')  # Field name made lowercase.
    logstime = models.TextField(db_column='Logstime', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=3, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    shiftend = models.DateTimeField(db_column='Shiftend', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Temp_Attn'


class TempBank(models.Model):
    eno = models.CharField(db_column='Eno', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bankacno = models.CharField(db_column='Bankacno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ifsccode = models.CharField(db_column='IFSCcode', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bankcode = models.CharField(db_column='Bankcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Temp_Bank'




class Tempauditnames(models.Model):
    empid = models.IntegerField(db_column='Empid', blank=True, null=True)  # Field name made lowercase.
    empno = models.CharField(db_column='Empno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tempauditnames'


class Tempbonusrnr(models.Model):
    empid = models.IntegerField(db_column='Empid', blank=True, null=True)  # Field name made lowercase.
    empno = models.CharField(db_column='Empno', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    rempid = models.CharField(db_column='Rempid', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    runitid = models.CharField(db_column='Runitid', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    nrempid = models.CharField(db_column='NRempid', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    nrunitid = models.CharField(db_column='NRunitid', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TempbonusRNR'


class Tempfamilydet(models.Model):
    oldplant = models.CharField(db_column='OldPlant', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    oldempno = models.CharField(db_column='OldEmpno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    newplant = models.CharField(db_column='NewPlant', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    newempno = models.CharField(db_column='NewEmpno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='Empid', blank=True, null=True)  # Field name made lowercase.
    relname = models.CharField(db_column='Relname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    relshiip = models.CharField(db_column='Relshiip', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    rdob = models.DateField(db_column='Rdob', blank=True, null=True)  # Field name made lowercase.
    rage = models.CharField(db_column='Rage', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    rnominee = models.BooleanField(db_column='Rnominee', blank=True, null=True)  # Field name made lowercase.
    rocccp = models.CharField(db_column='Rocccp', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tempfamilydet'


class Tempkycupdate(models.Model):
    oldplant = models.CharField(db_column='OldPlant', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    oldempno = models.CharField(db_column='OldEmpno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    newplant = models.CharField(db_column='NewPlant', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    newempno = models.CharField(db_column='NewEmpno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    newempid = models.IntegerField(db_column='NewEmpid', blank=True, null=True)  # Field name made lowercase.
    aadhar = models.CharField(db_column='Aadhar', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ifscode = models.CharField(db_column='IFSCode', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bankacno = models.CharField(db_column='Bankacno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    branchname = models.CharField(db_column='Branchname', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    uanno = models.CharField(db_column='UANno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    esino = models.CharField(db_column='ESIno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pfno = models.CharField(db_column='PFno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    panno = models.CharField(db_column='PANno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bgid = models.IntegerField(db_column='Bgid', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tempkycupdate'




class Tempsalimport(models.Model):
    empid = models.IntegerField(db_column='Empid', blank=True, null=True)  # Field name made lowercase.
    empno = models.CharField(db_column='Empno', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    salbasis = models.CharField(db_column='SalBasis', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    salcode = models.CharField(db_column='Salcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    salamt = models.DecimalField(db_column='Salamt', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tempsalimport'


class Tempshiftcodeupdate(models.Model):
    empid = models.IntegerField(db_column='Empid', blank=True, null=True)  # Field name made lowercase.
    shiftcode = models.CharField(db_column='Shiftcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tempshiftcodeupdate'


class TmpautosftAttnActdaily(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    attndt = models.DateTimeField(db_column='Attndt')  # Field name made lowercase.
    wrkdivid = models.IntegerField(db_column='WrkdivID')  # Field name made lowercase.
    shiftcode = models.CharField(db_column='Shiftcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    checkin = models.DateTimeField(db_column='Checkin', blank=True, null=True)  # Field name made lowercase.
    checkout = models.DateTimeField(db_column='Checkout', blank=True, null=True)  # Field name made lowercase.
    perhrs = models.IntegerField(db_column='Perhrs')  # Field name made lowercase.
    tothrs = models.IntegerField(db_column='Tothrs')  # Field name made lowercase.
    payhrs = models.IntegerField(db_column='Payhrs')  # Field name made lowercase.
    diffhrs = models.IntegerField(db_column='Diffhrs')  # Field name made lowercase.
    fnshift = models.DecimalField(db_column='FNshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    anshift = models.DecimalField(db_column='ANshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    lshift = models.DecimalField(db_column='Lshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    regshift = models.DecimalField(db_column='Regshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    tallow = models.DecimalField(db_column='Tallow', max_digits=18, decimal_places=2)  # Field name made lowercase.
    regot = models.DecimalField(db_column='RegOT', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bot = models.DecimalField(db_column='BOT', max_digits=18, decimal_places=2)  # Field name made lowercase.
    extraot = models.DecimalField(db_column='ExtraOT', max_digits=18, decimal_places=2)  # Field name made lowercase.
    totalot = models.DecimalField(db_column='TotalOT', max_digits=18, decimal_places=2)  # Field name made lowercase.
    la = models.IntegerField(db_column='LA')  # Field name made lowercase.
    ed = models.IntegerField(db_column='ED')  # Field name made lowercase.
    mustattn = models.CharField(db_column='Mustattn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isintimatedleave = models.BooleanField(db_column='IsIntimatedLeave')  # Field name made lowercase.
    islock = models.BooleanField(db_column='Islock')  # Field name made lowercase.
    wgen = models.BooleanField(db_column='Wgen')  # Field name made lowercase.
    mgen = models.BooleanField(db_column='Mgen')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    anlcode = models.CharField(db_column='ANLcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    fnlcode = models.CharField(db_column='FNLcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    totshift = models.DecimalField(db_column='Totshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    extmachine = models.DecimalField(db_column='Extmachine', max_digits=18, decimal_places=2)  # Field name made lowercase.
    extallow = models.DecimalField(db_column='Extallow', max_digits=18, decimal_places=2)  # Field name made lowercase.
    compshift = models.DecimalField(db_column='Compshift', max_digits=18, decimal_places=2)  # Field name made lowercase.
    compot = models.DecimalField(db_column='Compot', max_digits=18, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TmpAutosft_Attn_Actdaily'


class TmpautosftAttnDaily(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    attndt = models.DateTimeField(db_column='Attndt')  # Field name made lowercase.
    wrkdivid = models.IntegerField(db_column='WrkdivID')  # Field name made lowercase.
    shiftcode = models.CharField(db_column='Shiftcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    checkin = models.DateTimeField(db_column='Checkin', blank=True, null=True)  # Field name made lowercase.
    checkout = models.DateTimeField(db_column='Checkout', blank=True, null=True)  # Field name made lowercase.
    perhrs = models.IntegerField(db_column='Perhrs')  # Field name made lowercase.
    tothrs = models.IntegerField(db_column='Tothrs', blank=True, null=True)  # Field name made lowercase.
    lshift = models.DecimalField(db_column='Lshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    regshift = models.DecimalField(db_column='Regshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    tallow = models.DecimalField(db_column='Tallow', max_digits=18, decimal_places=2)  # Field name made lowercase.
    regot = models.IntegerField(db_column='RegOT')  # Field name made lowercase.
    la = models.IntegerField(db_column='LA')  # Field name made lowercase.
    ed = models.IntegerField(db_column='ED')  # Field name made lowercase.
    laded = models.IntegerField(db_column='Laded')  # Field name made lowercase.
    edded = models.IntegerField(db_column='Edded')  # Field name made lowercase.
    mustattn = models.CharField(db_column='Mustattn', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isintimatedleave = models.BooleanField(db_column='IsIntimatedLeave')  # Field name made lowercase.
    islock = models.BooleanField(db_column='Islock')  # Field name made lowercase.
    wgen = models.BooleanField(db_column='Wgen')  # Field name made lowercase.
    mgen = models.BooleanField(db_column='Mgen')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    break1 = models.DateTimeField(db_column='Break1', blank=True, null=True)  # Field name made lowercase.
    break2 = models.DateTimeField(db_column='Break2', blank=True, null=True)  # Field name made lowercase.
    fnshift = models.DecimalField(db_column='FNshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    anshift = models.DecimalField(db_column='ANshift', max_digits=18, decimal_places=3)  # Field name made lowercase.
    fnlcode = models.CharField(db_column='FNLcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    anlcode = models.CharField(db_column='ANLcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TmpAutosft_Attn_Daily'


class Tmpesi(models.Model):
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    esino = models.CharField(db_column='Esino', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    empname = models.CharField(db_column='Empname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    paydays = models.DecimalField(db_column='Paydays', max_digits=18, decimal_places=0)  # Field name made lowercase.
    esiamt = models.DecimalField(db_column='Esiamt', max_digits=18, decimal_places=0)  # Field name made lowercase.
    reasoncode = models.IntegerField(db_column='Reasoncode')  # Field name made lowercase.
    dol = models.DateTimeField(db_column='Dol', blank=True, null=True)  # Field name made lowercase.
    empno = models.CharField(db_column='Empno', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TmpESI'


class Tmpinc(models.Model):
    empno = models.CharField(db_column='Empno', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID', blank=True, null=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    reqdt = models.DateTimeField(db_column='Reqdt', blank=True, null=True)  # Field name made lowercase.
    effdt = models.DateTimeField(db_column='Effdt', blank=True, null=True)  # Field name made lowercase.
    incfor = models.CharField(db_column='Incfor', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    inctype = models.CharField(db_column='Inctype', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    reason = models.CharField(db_column='Reason', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    incmode = models.CharField(db_column='Incmode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ia01 = models.DecimalField(db_column='IA01', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ia02 = models.DecimalField(db_column='IA02', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ia03 = models.DecimalField(db_column='IA03', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ia04 = models.DecimalField(db_column='IA04', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ia05 = models.DecimalField(db_column='IA05', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ia12 = models.DecimalField(db_column='IA12', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ia13 = models.DecimalField(db_column='IA13', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ia14 = models.DecimalField(db_column='IA14', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ia15 = models.DecimalField(db_column='IA15', max_digits=18, decimal_places=2)  # Field name made lowercase.
    itot = models.DecimalField(db_column='ITOT', max_digits=26, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TmpInc'


class Tmppf(models.Model):
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    uanno = models.CharField(db_column='Uanno', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    empname = models.CharField(db_column='Empname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    grossamt = models.DecimalField(db_column='Grossamt', max_digits=18, decimal_places=0)  # Field name made lowercase.
    epfwages = models.DecimalField(db_column='EPFwages', max_digits=18, decimal_places=0)  # Field name made lowercase.
    epswages = models.DecimalField(db_column='EPSwages', max_digits=18, decimal_places=0)  # Field name made lowercase.
    edliwages = models.DecimalField(db_column='EDLIwages', max_digits=18, decimal_places=0)  # Field name made lowercase.
    eeshare = models.DecimalField(db_column='EEshare', max_digits=18, decimal_places=0)  # Field name made lowercase.
    epsshare = models.DecimalField(db_column='EPSshare', max_digits=18, decimal_places=0)  # Field name made lowercase.
    ershare = models.DecimalField(db_column='ERshare', max_digits=18, decimal_places=0)  # Field name made lowercase.
    lopdays = models.DecimalField(db_column='Lopdays', max_digits=18, decimal_places=0)  # Field name made lowercase.
    refund = models.DecimalField(db_column='Refund', max_digits=18, decimal_places=0)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TmpPF'


class TmpAutosft(models.Model):
    emono = models.CharField(db_column='Emono', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    attndte = models.DateTimeField(db_column='AttnDte', blank=True, null=True)  # Field name made lowercase.
    sft = models.DecimalField(db_column='Sft', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    plant = models.CharField(db_column='Plant', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    musatttn = models.CharField(db_column='Musatttn', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tmp_AutoSft'


class TmpAutosft1(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empno = models.CharField(db_column='Empno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    attndte = models.DateTimeField(db_column='AttnDte', blank=True, null=True)  # Field name made lowercase.
    sft = models.DecimalField(db_column='Sft', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    plant = models.CharField(db_column='Plant', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    musatttn = models.CharField(db_column='Musatttn', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tmp_AutoSft1'


class TmpPlantshift(models.Model):
    id = models.IntegerField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    shiftcode = models.CharField(db_column='Shiftcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    shiftname = models.CharField(db_column='Shiftname', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    earlystart = models.TimeField(db_column='Earlystart', blank=True, null=True)  # Field name made lowercase.
    shiftstart = models.TimeField(db_column='Shiftstart', blank=True, null=True)  # Field name made lowercase.
    t1start = models.TimeField(db_column='T1start', blank=True, null=True)  # Field name made lowercase.
    t1end = models.TimeField(db_column='T1end', blank=True, null=True)  # Field name made lowercase.
    lstart = models.TimeField(db_column='Lstart', blank=True, null=True)  # Field name made lowercase.
    lend = models.TimeField(db_column='Lend', blank=True, null=True)  # Field name made lowercase.
    t2start = models.TimeField(db_column='T2start', blank=True, null=True)  # Field name made lowercase.
    t2end = models.TimeField(db_column='T2end', blank=True, null=True)  # Field name made lowercase.
    shiftend = models.TimeField(db_column='Shiftend', blank=True, null=True)  # Field name made lowercase.
    ingr = models.IntegerField(db_column='Ingr', blank=True, null=True)  # Field name made lowercase.
    outgr = models.IntegerField(db_column='Outgr', blank=True, null=True)  # Field name made lowercase.
    otstart = models.TimeField(db_column='OTstart', blank=True, null=True)  # Field name made lowercase.
    otend = models.TimeField(db_column='OTend', blank=True, null=True)  # Field name made lowercase.
    isprevday = models.BooleanField(db_column='Isprevday')  # Field name made lowercase.
    isearlyot = models.BooleanField(db_column='IsearlyOT', blank=True, null=True)  # Field name made lowercase.
    maxot = models.TimeField(db_column='MaxOT', blank=True, null=True)  # Field name made lowercase.
    validbreaks = models.BooleanField(db_column='Validbreaks', blank=True, null=True)  # Field name made lowercase.
    isauto = models.BooleanField(db_column='Isauto', blank=True, null=True)  # Field name made lowercase.
    autotimebreaks = models.BooleanField(db_column='Autotimebreaks', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    astart = models.DateTimeField(db_column='Astart', blank=True, null=True)  # Field name made lowercase.
    aend = models.DateTimeField(db_column='Aend', blank=True, null=True)  # Field name made lowercase.
    aastart = models.DateTimeField(db_column='Aastart', blank=True, null=True)  # Field name made lowercase.
    aotstart = models.DateTimeField(db_column='Aotstart', blank=True, null=True)  # Field name made lowercase.
    aaend = models.DateTimeField(db_column='Aaend', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tmp_Plantshift'


class Tmpapproval(models.Model):
    tmpid = models.IntegerField(db_column='TmpID', primary_key=True)  # Field name made lowercase.
    tbldesc = models.CharField(db_column='Tbldesc', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tblname = models.CharField(db_column='Tblname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    orglevel = models.IntegerField(db_column='Orglevel')  # Field name made lowercase.
    parentlevel = models.IntegerField(db_column='Parentlevel')  # Field name made lowercase.
    appstatus = models.CharField(db_column='Appstatus', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='Empid', blank=True, null=True)  # Field name made lowercase.
    refid = models.IntegerField(db_column='Refid', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tmpapproval'


class Tmpded(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empno = models.CharField(db_column='Empno', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID', blank=True, null=True)  # Field name made lowercase.
    dedcode = models.CharField(db_column='Dedcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    dedfrom = models.DateTimeField(db_column='Dedfrom')  # Field name made lowercase.
    dedamt = models.DecimalField(db_column='Dedamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tmpded'


class Tmpdedcheck(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    fromdate = models.DateTimeField(db_column='Fromdate')  # Field name made lowercase.
    todate = models.DateTimeField(db_column='Todate')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    gramt = models.DecimalField(db_column='Gramt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d01 = models.DecimalField(db_column='D01', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d02 = models.DecimalField(db_column='D02', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d03 = models.DecimalField(db_column='D03', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d04 = models.DecimalField(db_column='D04', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d05 = models.DecimalField(db_column='D05', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d06 = models.DecimalField(db_column='D06', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d07 = models.DecimalField(db_column='D07', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d08 = models.DecimalField(db_column='D08', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d09 = models.DecimalField(db_column='D09', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d10 = models.DecimalField(db_column='D10', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d11 = models.DecimalField(db_column='D11', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d12 = models.DecimalField(db_column='D12', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d13 = models.DecimalField(db_column='D13', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d14 = models.DecimalField(db_column='D14', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d15 = models.DecimalField(db_column='D15', max_digits=18, decimal_places=2)  # Field name made lowercase.
    dtot = models.DecimalField(db_column='DTOT', max_digits=32, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    netamt = models.DecimalField(db_column='Netamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    dedlimit = models.DecimalField(db_column='Dedlimit', max_digits=23, decimal_places=6, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tmpdedcheck'


class Tmphemp(models.Model):
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tmphemp'


class Tmpotimport(models.Model):
    smonth = models.DateTimeField(db_column='Smonth')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empno = models.CharField(db_column='Empno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    d01 = models.DecimalField(db_column='D01', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d02 = models.DecimalField(db_column='D02', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d03 = models.DecimalField(db_column='D03', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d04 = models.DecimalField(db_column='D04', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d05 = models.DecimalField(db_column='D05', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d06 = models.DecimalField(db_column='D06', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d07 = models.DecimalField(db_column='D07', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d08 = models.DecimalField(db_column='D08', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d09 = models.DecimalField(db_column='D09', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d10 = models.DecimalField(db_column='D10', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d11 = models.DecimalField(db_column='D11', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d12 = models.DecimalField(db_column='D12', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d13 = models.DecimalField(db_column='D13', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d14 = models.DecimalField(db_column='D14', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d15 = models.DecimalField(db_column='D15', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d16 = models.DecimalField(db_column='D16', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d17 = models.DecimalField(db_column='D17', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d18 = models.DecimalField(db_column='D18', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d19 = models.DecimalField(db_column='D19', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d20 = models.DecimalField(db_column='D20', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d21 = models.DecimalField(db_column='D21', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d22 = models.DecimalField(db_column='D22', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d23 = models.DecimalField(db_column='D23', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d24 = models.DecimalField(db_column='D24', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d25 = models.DecimalField(db_column='D25', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d26 = models.DecimalField(db_column='D26', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d27 = models.DecimalField(db_column='D27', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d28 = models.DecimalField(db_column='D28', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d29 = models.DecimalField(db_column='D29', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d30 = models.DecimalField(db_column='D30', max_digits=18, decimal_places=2)  # Field name made lowercase.
    d31 = models.DecimalField(db_column='D31', max_digits=18, decimal_places=2)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tmpotimport'


class Tmpsal(models.Model):
    empno = models.CharField(db_column='Empno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    a01 = models.DecimalField(db_column='A01', max_digits=18, decimal_places=2)  # Field name made lowercase.
    a03 = models.DecimalField(db_column='A03', max_digits=18, decimal_places=2)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tmpsal'


class Tmpxded(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    deddt = models.DateTimeField(db_column='Deddt')  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empno = models.CharField(db_column='Empno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID', blank=True, null=True)  # Field name made lowercase.
    refid = models.IntegerField(db_column='RefID', blank=True, null=True)  # Field name made lowercase.
    fromdt = models.DateTimeField(db_column='Fromdt', blank=True, null=True)  # Field name made lowercase.
    todt = models.DateTimeField(db_column='Todt', blank=True, null=True)  # Field name made lowercase.
    dedmode = models.CharField(db_column='Dedmode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    canded = models.DecimalField(db_column='Canded', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oded1 = models.DecimalField(db_column='Oded1', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oded2 = models.DecimalField(db_column='Oded2', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oded3 = models.DecimalField(db_column='Oded3', max_digits=18, decimal_places=2)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tmpxded'


class Tmpxdedcheck(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    fromdt = models.DateTimeField(db_column='Fromdt')  # Field name made lowercase.
    todt = models.DateTimeField(db_column='Todt')  # Field name made lowercase.
    gramt = models.DecimalField(db_column='Gramt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    canded = models.DecimalField(db_column='Canded', max_digits=18, decimal_places=2)  # Field name made lowercase.
    loanded = models.DecimalField(db_column='Loanded', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oded1 = models.DecimalField(db_column='Oded1', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oded2 = models.DecimalField(db_column='Oded2', max_digits=18, decimal_places=2)  # Field name made lowercase.
    oded3 = models.DecimalField(db_column='Oded3', max_digits=18, decimal_places=2)  # Field name made lowercase.
    dtot = models.DecimalField(db_column='Dtot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    ntot = models.DecimalField(db_column='Ntot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    uid = models.IntegerField(db_column='UID', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tmpxdedcheck'


class Userroles(models.Model):
    roleid = models.AutoField(db_column='RoleID', primary_key=True)  # Field name made lowercase.
    rolename = models.CharField(db_column='RoleName', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    userid = models.IntegerField(null=True, blank=True) 

    class Meta:
        managed = False
        db_table = 'UserRoles'

class Users(models.Model):
    userid = models.AutoField(db_column='UserID', primary_key=True)  # Field name made lowercase.
    username = models.CharField(db_column='UserName', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    password = models.CharField(db_column='Password', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    comment = models.TextField(db_column='Comment', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    passwordquestion = models.CharField(db_column='PasswordQuestion', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    passwordanswer = models.CharField(db_column='PasswordAnswer', max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isapprover = models.BooleanField(db_column='IsApprover', blank=True, null=True)  # Field name made lowercase.
    lastactivitydate = models.DateTimeField(db_column='LastActivityDate', blank=True, null=True)  # Field name made lowercase.       
    lastlogindate = models.DateTimeField(db_column='LastLoginDate', blank=True, null=True)  # Field name made lowercase.
    lastpasswordchangeddate = models.DateTimeField(db_column='LastPasswordChangedDate', blank=True, null=True)  # Field name made lowercase.
    creationdate = models.DateTimeField(db_column='CreationDate', blank=True, null=True)  # Field name made lowercase.
    islockedout = models.BooleanField(db_column='IsLockedOut', blank=True, null=True)  # Field name made lowercase.
    lastlockedoutdate = models.DateTimeField(db_column='LastLockedOutDate', blank=True, null=True)  # Field name made lowercase.     
    failedpasswordattemptcount = models.IntegerField(db_column='FailedPasswordAttemptCount', blank=True, null=True)  # Field name made lowercase.
    failedpasswordattemptwindowstart = models.DateTimeField(db_column='FailedPasswordAttemptWindowStart', blank=True, null=True)  # Field name made lowercase.
    failedpasswordanswerattemptcount = models.IntegerField(db_column='FailedPasswordAnswerAttemptCount', blank=True, null=True)  # Field name made lowercase.
    failedpasswordanswerattemptwindowstart = models.DateTimeField(db_column='FailedPasswordAnswerAttemptWindowStart', blank=True, null=True)  # Field name made lowercase.
    usertype = models.CharField(db_column='Usertype', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    orglevel = models.IntegerField(db_column='Orglevel', blank=True, null=True)  # Field name made lowercase.
    parentlevel = models.IntegerField(db_column='Parentlevel', blank=True, null=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID', blank=True, null=True)  # Field name made lowercase.
    profilephoto = models.TextField(db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    fullname = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    plantcode = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    active = models.IntegerField(blank=True, null=True)
    usercatg = models.CharField(db_column='Usercatg', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    session_key = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    groupid = models.CharField(max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Users'


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS')

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS')
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS')

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128, db_collation='SQL_Latin1_General_CP1_CI_AS')
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.BooleanField()
    username = models.CharField(unique=True, max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS')
    first_name = models.CharField(max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS')
    last_name = models.CharField(max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS')
    email = models.CharField(max_length=254, db_collation='SQL_Latin1_General_CP1_CI_AS')
    is_staff = models.BooleanField()
    is_active = models.BooleanField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    object_repr = models.CharField(max_length=200, db_collation='SQL_Latin1_General_CP1_CI_AS')
    action_flag = models.SmallIntegerField()
    change_message = models.TextField(db_collation='SQL_Latin1_General_CP1_CI_AS')
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS')
    model = models.CharField(max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS')

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    app = models.CharField(max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS')
    name = models.CharField(max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS')
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40, db_collation='SQL_Latin1_General_CP1_CI_AS')
    session_data = models.TextField(db_collation='SQL_Latin1_General_CP1_CI_AS')
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'


class EssTempAttn(models.Model):
    id = models.BigAutoField(primary_key=True)
    biorefno = models.CharField(db_column='Biorefno', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    attndt = models.DateTimeField(db_column='Attndt')  # Field name made lowercase.
    shiftcode = models.CharField(db_column='Shiftcode', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    earlystart = models.DateTimeField(db_column='Earlystart', blank=True, null=True)  # Field name made lowercase.
    shiftstart = models.DateTimeField(db_column='Shiftstart', blank=True, null=True)  # Field name made lowercase.
    chkin = models.DateTimeField(db_column='Chkin', blank=True, null=True)  # Field name made lowercase.
    attn = models.CharField(db_column='Attn', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    la = models.IntegerField(db_column='La')  # Field name made lowercase.
    lastout = models.DateTimeField(db_column='Lastout', blank=True, null=True)  # Field name made lowercase.
    logcount = models.IntegerField(db_column='Logcount')  # Field name made lowercase.
    logstime = models.CharField(db_column='Logstime', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=3, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    shiftend = models.DateTimeField(db_column='Shiftend', blank=True, null=True)  # Field name made lowercase.
    empid = models.ForeignKey(MasEmpOfficial, models.DO_NOTHING, db_column='EmpID')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ess_temp_attn'


class GennhrUggroups(models.Model):
    groupid = models.AutoField(db_column='GroupID', primary_key=True)  # Field name made lowercase.
    label = models.CharField(db_column='Label', max_length=300, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'gennhr_uggroups'


class GennhrUgmembers(models.Model):
    username = models.CharField(db_column='UserName', primary_key=True, max_length=300, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase. The composite primary key (UserName, GroupID) found, that is not supported. The first column is selected.
    groupid = models.IntegerField(db_column='GroupID')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'gennhr_ugmembers'
        unique_together = (('username', 'groupid'),)


class GennhrUgrights(models.Model):
    tablename = models.CharField(db_column='TableName', max_length=300, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    groupid = models.IntegerField(db_column='GroupID')  # Field name made lowercase.
    accessmask = models.CharField(db_column='AccessMask', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    page = models.CharField(db_column='Page', primary_key=True, max_length=300, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    pageid = models.IntegerField(db_column='Pageid', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'gennhr_ugrights'

class Tmploanded(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    fromdt = models.DateTimeField(db_column='Fromdt')  # Field name made lowercase.
    todt = models.DateTimeField(db_column='Todt')  # Field name made lowercase.
    dedmode = models.CharField(db_column='Dedmode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    refid = models.IntegerField(db_column='RefID', blank=True, null=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID', blank=True, null=True)  # Field name made lowercase.
    gramt = models.DecimalField(db_column='Gramt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    dedeligible = models.DecimalField(db_column='Dedeligible', max_digits=18, decimal_places=2)  # Field name made lowercase.
    dedtot = models.DecimalField(db_column='Dedtot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    noofdues = models.DecimalField(db_column='Noofdues', max_digits=18, decimal_places=2)  # Field name made lowercase.
    dueamt = models.DecimalField(db_column='Dueamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bot = models.DecimalField(db_column='Bot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    xot = models.DecimalField(db_column='Xot', max_digits=18, decimal_places=2)  # Field name made lowercase.
    rded = models.DecimalField(db_column='Rded', max_digits=18, decimal_places=2)  # Field name made lowercase.
    bded = models.DecimalField(db_column='Bded', max_digits=18, decimal_places=2)  # Field name made lowercase.
    xded = models.DecimalField(db_column='Xded', max_digits=18, decimal_places=2)  # Field name made lowercase.
    diffamt = models.DecimalField(db_column='Diffamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Tmploanded'


class Comsettings(models.Model):
    id = models.IntegerField(primary_key=True)
    adjredirect = models.CharField(max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS')

    class Meta:
        managed = False
        db_table = 'comsettings'      

class MasAgentdocument(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    docname = models.CharField(db_column='Docname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    docno = models.CharField(db_column='Docno', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    attachment = models.CharField(db_column='Attachment', max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_AgentDocument'

class EntEmpAgent(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    aadhaarno = models.CharField(db_column='Aadhaarno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    agentid = models.IntegerField(db_column='AgentID')  # Field name made lowercase.
    partnerid = models.IntegerField(db_column='PartnerID', blank=True, null=True)  # Field name made lowercase.
    commamt = models.DecimalField(db_column='Commamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    isreplace = models.BooleanField(db_column='Isreplace')  # Field name made lowercase.
    opdays = models.DecimalField(db_column='Opdays', max_digits=18, decimal_places=2)  # Field name made lowercase.
    appstatus = models.CharField(db_column='Appstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.
    islock = models.BooleanField(db_column='Islock')  # Field name made lowercase.
    isotc = models.BooleanField(db_column='Isotc')  # Field name made lowercase.
    remarks = models.CharField(db_column='Remarks', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    openingamt = models.DecimalField(db_column='Openingamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    nooftimes = models.IntegerField(db_column='Nooftimes', blank=True, null=True)  # Field name made lowercase.
    isprinted = models.BooleanField(db_column='Isprinted')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Emp_Agent'                


class EntPermission(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.     
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    permissionid = models.IntegerField(db_column='Permissionid')  # Field name made lowercase.
    attndt = models.DateTimeField(db_column='Attndt')  # Field name made lowercase.
    reqfrom = models.TimeField(db_column='Reqfrom')  # Field name made lowercase.
    reqto = models.TimeField(db_column='Reqto')  # Field name made lowercase.
    reqperhr = models.TimeField(db_column='Reqperhr', blank=True, null=True)  # Field name made lowercase.
    perreason = models.CharField(db_column='Perreason', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    actfrom = models.TimeField(db_column='Actfrom', blank=True, null=True)  # Field name made lowercase.
    actto = models.TimeField(db_column='Actto', blank=True, null=True)  # Field name made lowercase.
    acthr = models.TimeField(db_column='Acthr', blank=True, null=True)  # Field name made lowercase.
    appstatus = models.CharField(db_column='Appstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    appcomments = models.CharField(db_column='Appcomments', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    description = models.CharField(db_column='Description', max_length=200, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ent_permission'

class MasPermission(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.     
    permissionname = models.CharField(db_column='Permissionname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.        
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'mas_permission'

class SoftwareMedia(models.Model):
    mediaid = models.AutoField(db_column='MediaID', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    filename = models.CharField(db_column='Filename', max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Software_Media'    

class EntAgentpaymentdetails(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    transdt = models.DateTimeField(db_column='Transdt')  # Field name made lowercase.
    transtype = models.CharField(db_column='Transtype', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    reftype = models.CharField(db_column='Reftype', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    refid = models.IntegerField(db_column='RefID')  # Field name made lowercase.
    empid = models.IntegerField(db_column='EmpID')  # Field name made lowercase.
    transamt = models.DecimalField(db_column='Transamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    releasestatus = models.CharField(db_column='Releasestatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    paidstatus = models.CharField(db_column='Paidstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Agentpaymentdetails'        

class EntAgentpayment(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    transdt = models.DateTimeField(db_column='Transdt')  # Field name made lowercase.
    transtype = models.CharField(db_column='Transtype', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    reftype = models.CharField(db_column='Reftype', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    refid = models.IntegerField(db_column='RefID')  # Field name made lowercase.
    payid = models.IntegerField(db_column='PayID')  # Field name made lowercase.
    bankcode = models.CharField(db_column='Bankcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ifscode = models.CharField(db_column='IFScode', max_length=11, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    bankacno = models.CharField(db_column='Bankacno', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    branchname = models.CharField(db_column='Branchname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    paiddt = models.DateTimeField(db_column='Paiddt', blank=True, null=True)  # Field name made lowercase.
    transamt = models.DecimalField(db_column='Transamt', max_digits=18, decimal_places=2)  # Field name made lowercase.
    releasestatus = models.CharField(db_column='Releasestatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    paidstatus = models.CharField(db_column='Paidstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.CharField(db_column='Updatedby', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ent_Agentpayment'
        
class HrmsUrights(models.Model):
    tablename = models.CharField(db_column='TableName', max_length=300, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    groupid = models.IntegerField(db_column='GroupID')  # Field name made lowercase.
    accessmask = models.CharField(db_column='AccessMask', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    page = models.CharField(db_column='Page', max_length=300, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    pageid = models.IntegerField(db_column='Pageid', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'HRMS_urights'


class MasMinsalary(models.Model):
    capacityid = models.IntegerField(db_column='CapacityID')
    salcode = models.CharField(db_column='Salcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')
    wage = models.DecimalField(db_column='Wage', max_digits=18, decimal_places=2)
    salamt = models.DecimalField(db_column='Salamt', max_digits=18, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'Mas_Minsalary'
        unique_together = (('capacityid', 'salcode'),) 
        
#----CANTEEN MANAGEMENT SYSTEM--CMS----

class CmsMasMealtype(models.Model):
    mtypeid = models.AutoField(db_column='Mtypeid', primary_key=True)  # Field name made lowercase.
    mtype = models.CharField(db_column='Mtype', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    shortname = models.CharField(db_column='Shortname', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    mrate = models.DecimalField(db_column='Mrate', max_digits=18, decimal_places=2)  # Field name made lowercase.       
    isbio = models.BooleanField(db_column='Isbio')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.    
    updatedby = models.CharField(db_column='Updatedby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.    
    createdby = models.CharField(db_column='Createdby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'CMS_Mas_Mealtype'
        
class CmsMasCantime(models.Model):
    cantimeid = models.AutoField(db_column='Cantimeid', primary_key=True)  # Field name made lowercase.
    starttime = models.TimeField(db_column='Starttime')  # Field name made lowercase.
    endtime = models.TimeField(db_column='Endtime')  # Field name made lowercase.
    mtypeid = models.IntegerField(db_column='Mtypeid')  # Field name made lowercase.
    isnextday = models.BooleanField(db_column='Isnextday')  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.    
    updatedby = models.CharField(db_column='Updatedby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.    

    class Meta:
        managed = False
        db_table = 'CMS_Mas_Cantime'
        
class CmsMasGuestcatg(models.Model):
    guestcatgid = models.AutoField(db_column='Guestcatgid', primary_key=True)  # Field name made lowercase.
    guestcatg = models.CharField(db_column='Guestcatg', unique=True, max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isactive = models.BooleanField(db_column='Isactive')  # Field name made lowercase.
    updatedby = models.IntegerField(db_column='Updatedby', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.    
    createdby = models.CharField(db_column='Createdby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.    

    class Meta:
        managed = False
        db_table = 'CMS_Mas_GuestCatg'
        
class CmsEntManual(models.Model):
    manualid = models.AutoField(db_column='Manualid', primary_key=True)  # Field name made lowercase.
    deddate = models.DateTimeField(db_column='Deddate')  # Field name made lowercase.
    empid = models.IntegerField(db_column='Empid')  # Field name made lowercase.
    mtypeid = models.IntegerField(db_column='Mtypeid')  # Field name made lowercase.
    mqty = models.IntegerField(db_column='Mqty', blank=True, null=True)  # Field name made lowercase.
    mamount = models.DecimalField(db_column='Mamount', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    createdby = models.CharField(db_column='Createdby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.    
    updatedby = models.CharField(db_column='Updatedby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.    

    class Meta:
        managed = False
        db_table = 'CMS_Ent_Manual'
        
class CmsEntGuest(models.Model):
    guestid = models.AutoField(db_column='Guestid', primary_key=True)  # Field name made lowercase.
    deddate = models.DateTimeField(db_column='Deddate')  # Field name made lowercase.
    guestcatg = models.IntegerField(db_column='Guestcatg')  # Field name made lowercase.
    remainder = models.CharField(db_column='Remainder', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mtypeid = models.IntegerField(db_column='Mtypeid')  # Field name made lowercase.
    mqty = models.IntegerField(db_column='Mqty')  # Field name made lowercase.
    mrate = models.DecimalField(db_column='Mrate', max_digits=18, decimal_places=2)  # Field name made lowercase.       
    mamount = models.DecimalField(db_column='Mamount', max_digits=18, decimal_places=2)  # Field name made lowercase.   
    createdby = models.CharField(db_column='Createdby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.    
    updatedby = models.CharField(db_column='Updatedby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.    

    class Meta:
        managed = False
        db_table = 'CMS_Ent_Guest'
        
        
class CmsMasMachine(models.Model):
    mcid = models.AutoField(db_column='Mcid', primary_key=True)  # Field name made lowercase.
    plantcode = models.CharField(db_column='Plantcode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    mcip = models.CharField(db_column='Mcip', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    mctype = models.CharField(db_column='Mctype', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    astatus = models.BooleanField(db_column='Astatus')  # Field name made lowercase.
    attnfor = models.CharField(db_column='Attnfor', max_length=5, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    isot = models.BooleanField(db_column='Isot')  # Field name made lowercase.
    devlocation = models.CharField(db_column='Devlocation', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isattn = models.BooleanField(db_column='Isattn')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'CMS_Mas_Machine'
        
class CmsEntDeddetails(models.Model):
    deddetailid = models.AutoField(db_column='Deddetailid', primary_key=True)  # Field name made lowercase.
    deddate = models.DateTimeField(db_column='Deddate')  # Field name made lowercase.
    empid = models.IntegerField(db_column='Empid')  # Field name made lowercase.
    mtypeid = models.IntegerField(db_column='Mtypeid')  # Field name made lowercase.
    mqty = models.IntegerField(db_column='Mqty')  # Field name made lowercase.
    mrate = models.DecimalField(db_column='Mrate', max_digits=18, decimal_places=2)  # Field name made lowercase.       
    mamount = models.DecimalField(db_column='Mamount', max_digits=18, decimal_places=2)  # Field name made lowercase.   

    class Meta:
        managed = False
        db_table = 'CMS_Ent_Deddetails'
        
class CmsRdata(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    eno = models.CharField(db_column='Eno', max_length=12, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    date = models.DateField(db_column='Date')  # Field name made lowercase.
    mcid = models.IntegerField(db_column='Mcid')  # Field name made lowercase.
    tmmn = models.IntegerField(db_column='Tmmn', blank=True, null=True)  # Field name made lowercase.
    flag = models.IntegerField(db_column='Flag', blank=True, null=True)  # Field name made lowercase.
    logdatetime = models.DateTimeField(db_column='Logdatetime', blank=True, null=True)  # Field name made lowercase.    
    empstatus = models.CharField(db_column='Empstatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    movementlogs = models.TextField(db_column='Movementlogs', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'CMS_Rdata'
        
class CmsMasMemenu(models.Model):
    wmpid = models.AutoField(db_column='Wmpid', primary_key=True)  # Field name made lowercase.
    day = models.CharField(db_column='Day', unique=True, max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    breakfast = models.CharField(db_column='Breakfast', max_length=200, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    lunch = models.CharField(db_column='Lunch', max_length=200, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    dinner = models.CharField(db_column='Dinner', max_length=200, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    updatedby = models.IntegerField(db_column='Updatedby', blank=True, null=True)  # Field name made lowercase.
    updateddate = models.DateTimeField(db_column='Updateddate', blank=True, null=True)  # Field name made lowercase.    
    createdby = models.CharField(db_column='Createdby', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    createddate = models.DateTimeField(db_column='Createddate', blank=True, null=True)  # Field name made lowercase.    

    class Meta:
        managed = False
        db_table = 'CMS_Mas_MeMenu'
        


        
