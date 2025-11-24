from django.db import models

# Create your models here.
class Logintable(models.Model):
    username=models.CharField(max_length=100,null=True,blank=True)
    password=models.CharField(max_length=50,null=True,blank=True)
    usertype=models.CharField(max_length=50,null=True,blank=True)

class Bustable(models.Model):
    bus_no=models.CharField(max_length=20,null=True,blank=True)
    latitude=models.FloatField(null=True,blank=True)
    longitude=models.FloatField(null=True,blank=True)
    source=models.CharField(max_length=50,null=True,blank=True)
    destination=models.CharField(max_length=50,null=True,blank=True)
    arrival=models.CharField(max_length=50,null=True,blank=True)
    departure=models.CharField(max_length=50,null=True,blank=True)
    bus_name=models.CharField(max_length=20,null=True,blank=True)
    status=models.CharField(max_length=20,null=True,blank=True)


    
class Usertable(models.Model):
    login_id=models.ForeignKey(Logintable,on_delete=models.CASCADE,null=True,blank=True)
    name=models.CharField(max_length=50,null=True,blank=True)
    mobile_number=models.BigIntegerField(null=True,blank=True)
    latitude=models.FloatField(null=True,blank=True)
    longitude=models.FloatField(null=True,blank=True)
    email=models.CharField(max_length=50,null=True,blank=True)
    idproof=models.FileField(upload_to="idproof/",null=True,blank=True)


class Complainttable(models.Model):
    complaint=models.CharField(max_length=500,null=True,blank=True)
    login_id=models.ForeignKey(Usertable,on_delete=models.CASCADE,null=True,blank=True)
    replay=models.CharField(max_length=500,null=True,blank=True)
    date=models.DateField(auto_now_add=True)
class Feedbacktable(models.Model):
    feedback=models.CharField(max_length=500,null=True,blank=True)
    login_id=models.ForeignKey(Usertable,on_delete=models.CASCADE,null=True,blank=True)
    date=models.DateField(auto_now_add=True)

class Vehicletable(models.Model):
    loginid=models.ForeignKey(Usertable,on_delete=models.CASCADE,null=True,blank=True)  
    vehicle_no=models.CharField(max_length=50,null=True,blank=True)
    image=models.FileField(null=True,blank=True,)
    lattitude=models.FloatField(null=True,blank=True)
    longitude=models.FloatField(null=True,blank=True)
class Bookingtable(models.Model):
    login_id=models.ForeignKey(Usertable,on_delete=models.CASCADE,null=True,blank=True)
    bookingtime=models.DateTimeField(auto_now_add=True)
    status=models.CharField(max_length=50,null=True,blank=True)
    vehicle_no=models.ForeignKey(Vehicletable,on_delete=models.CASCADE,null=True,blank=True)
class Lifttable(models.Model):
    login_id=models.ForeignKey(Usertable,on_delete=models.CASCADE,null=True,blank=True)
    vehicle_no=models.ForeignKey(Vehicletable,on_delete=models.CASCADE,null=True,blank=True)
    seats=models.IntegerField(null=True,blank=True)
class Ratingtable(models.Model):
    login_id=models.ForeignKey(Usertable,on_delete=models.CASCADE,null=True,blank=True)
    vehicle_no=models.ForeignKey(Vehicletable,on_delete=models.CASCADE,null=True,blank=True)
    rating=models.FloatField(null=True,blank=True)


        
    

