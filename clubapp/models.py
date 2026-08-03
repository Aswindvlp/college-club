from django.db import models

# Create your models here.
class  Loginmodel(models.Model):
    Username=models.CharField(max_length=100,null=True,blank=True)
    Password=models.CharField(max_length=100,null=True,blank=True)
    Usertype=models.CharField(max_length=100,null=True,blank=True) 
    
class Staffmodel(models.Model):
    Loginid=models.ForeignKey(Loginmodel,on_delete=models.CASCADE,null=True,blank=True)
    Staffid=models.IntegerField(null=True,blank=True)
    Fullname=models.CharField(max_length=50,null=True,blank=True)
    Email=models.CharField(max_length=50,null=True,blank=True)
    Phonenumber=models.BigIntegerField(blank=True,null=True)
    Dob=models.DateField(max_length=30,blank=True,null=True)   
    
class Clubmodel(models.Model):
    Department=models.CharField(max_length=100,null=True,blank=True)
    Clubname=models.CharField(max_length=50,blank=True,null=True)
    email=models.CharField(max_length=50,null=True,blank=True)
    Phno=models.BigIntegerField(blank=True,null=True)
    login_id=models.ForeignKey(Loginmodel,on_delete=models.CASCADE,null=True,blank=True)
    
class Studentmodel(models.Model): 
    email=models.CharField(max_length=30,blank=True,null=True)
    phonenumber=models.BigIntegerField(blank=True,null=True)
    dateofbirth=models.DateField(max_length=20,blank=True,null=True) 
    fullname=models.CharField(max_length=50,blank=True,null=True)
    Class=models.CharField(max_length=50,blank=True,null=True) 
    gender=models.CharField(max_length=30,blank=True,null=True) 
    age=models.IntegerField(blank=True,null=True)
    post=models.CharField(max_length=50,blank=True,null=True)   
    pincode=models.IntegerField(blank=True,null=True)
    place=models.CharField(max_length=30,blank=True,null=True)
    LOGINID=models.ForeignKey(Loginmodel ,on_delete=models.CASCADE,null=True,blank=True)
    Std=models.ForeignKey(Clubmodel,on_delete=models.CASCADE,null=True,blank=True)
    
class Complaintmodel(models.Model):
    Studentid=models.ForeignKey(Studentmodel,on_delete=models.CASCADE,null=True,blank=True)
    Complaint=models.CharField(max_length=50,null=True,blank=True)
    Replay=models.CharField(max_length=50,null=True,blank=True)
    Date=models.DateField(blank=True,null=True)  
    
class Feedbackmodel(models.Model):
    Feedback=models.CharField(max_length=100,null=True,blank=True)
    Studentid=models.ForeignKey(Studentmodel,on_delete=models.CASCADE,null=True,blank=True)

class Eventmodel(models.Model):
    Eventname=models.CharField(max_length=100,null=True,blank=True)  
    place=models.CharField(max_length=50,null=True,blank=True)
    Description=models.CharField(max_length=50,null=True,blank=True)
    Date=models.DateField(blank=True,null=True)
    Time=models.TimeField(null=True,blank=True)
    status=models.CharField(max_length=50,null=True,blank=True)
    club_id=models.ForeignKey(Clubmodel,on_delete=models.CASCADE,null=True,blank=True)
    image=models.ImageField(upload_to='profile/',null=True,blank=True)   
      
      

class  Requestmodel(models.Model):
     Eventid=models.ForeignKey(Eventmodel ,on_delete=models.CASCADE,null=True,blank=True)
     date=models.DateField(blank=True,auto_now=True)
     Status=models.CharField(max_length=50,null=True,blank=True,default='pending')
     description=models.CharField(max_length=50,null=True,blank=True)
     user_id=models.ForeignKey(Studentmodel,on_delete=models.CASCADE,null=True,blank=True)
       
class Notificationmodel(models.Model):
    Studentid=models.ForeignKey(Studentmodel,on_delete=models.CASCADE,null=True,blank=True)
    message=models.CharField(max_length=100,null=True,blank=True)
    CLUBID=models.ForeignKey(Clubmodel,on_delete=models.CASCADE,null=True,blank=True)
    read=models.BooleanField(default=False)
    DateTime=models.DateTimeField(auto_now=True,blank=True)
    
class winnersmodel(models.Model):
    CLUBID=models.ForeignKey(Clubmodel,on_delete=models.CASCADE,null=True,blank=True)
    Student_id=models.ForeignKey(Studentmodel,on_delete=models.CASCADE,null=True,blank=True)
    Eventid=models.ForeignKey(Eventmodel ,on_delete=models.CASCADE,null=True,blank=True)
    position=models.CharField(max_length=50,blank=True,null=True)
    
class Certificatemodel(models.Model):
    winner = models.ForeignKey(winnersmodel, on_delete=models.CASCADE)
    certificate = models.ImageField(upload_to='Certificate/')
    created_at = models.DateTimeField(auto_now_add=True)
    

             
    
    
       
