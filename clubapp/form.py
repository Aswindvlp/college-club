from django.forms import ModelForm
from clubapp.models import*

class Stdform(ModelForm):
    class Meta:
        model=Studentmodel
        fields=['fullname','gender','age','post','email','phonenumber','dateofbirth','pincode','place']
class replayform(ModelForm):
    class Meta:
        model=Complaintmodel
        fields=['Replay','Complaint']

class staffform(ModelForm):
    class Meta:
        model=  Staffmodel
        fields=['Fullname','Email','Phonenumber','Dob','Staffid',]
        
class clubform(ModelForm):
    class Meta:
        model=Clubmodel
        fields='__all__'  

class Eventform(ModelForm):
    class Meta:
        model=Eventmodel
        fields='__all__'
        
class Notificationform(ModelForm):
    class Meta:
        model=Notificationmodel
        fields='__all__'
        
class winnersform(ModelForm):
    class Meta:
        model = winnersmodel
        fields = ['Student_id', 'Eventid', 'position']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # ✅ Get only approved students (Studentmodel, not Requestmodel)
        approved_students = Studentmodel.objects.filter(
            id__in=Requestmodel.objects.filter(Status='Approved')
                   .values_list('user_id', flat=True)
        )
        self.fields['Student_id'].queryset = approved_students
class certificateform(ModelForm):
    class Meta:
        model=Certificatemodel
        fields='__all__'