

from ast import Delete
from urllib import request
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render,redirect
from django.views import View

from  clubapp.models import *
from .form import *

class Login(View):
    def get(self,request):
        return render(request,'Administration/login.html')
    def post(self,request):
     username=request.POST.get('Username')
     password=request.POST.get('Password')
     try:
        obj=Loginmodel.objects.get(Username=username,Password=password)
        request.session['user_id']=obj.id
        
        print(  request.session['user_id'])
        
        
        if obj.Usertype=='admin':
            return HttpResponse('''<script>alert('Login Successfull');window.location='adminhome'</script> ''')
        elif obj.Usertype=='club':
            return HttpResponse('''<script>alert('Login Successfull');window.location='clubhome'</script> ''')
        elif obj.Usertype=='staff':
            return HttpResponse('''<script>alert('Login Successfull');window.location='staffhome'</script> ''')
        else:
            
            return HttpResponse('''<script>alert('user invavid');window.location='/'</script> ''')
     except Loginmodel.DoesNotExist:
         return HttpResponse('''<script>alert('invalid credentials');window.location='/'</script> ''')  


class AdminHome(View):
    def get(self,request):
        return render(request,'administration/adminhome.html')
class club(View):
    def get(self,request):
        obj=Clubmodel.objects.all()
        return render(request,'administration/viewclubs.html',{'club':obj})
    
class student(View):
    def get(self,request):
        c=Studentmodel.objects.all()
        return render(request,'administration/studentsview.html',{'std':c})
class admineventview(View):
    def get(self,request):
        c=Requestmodel.objects.all()
        return render(request,'administration/viewevent.html',{'eview':c})
      
class complaint(View):
    def get(self,request):
        c=Complaintmodel.objects.all()
        return render(request,'administration/viewcomplaints.html',{'complaint':c})
    
class Replayview(View):
    def post(self, request, id):
        c=Complaintmodel.objects.get(id=id)
        Reply = request.POST.get('Replay')
        c.Replay=Reply
        c.save()
        return redirect('viewcomplaints')
    
class feedback(View):
    def get(self,request):
        c=Feedbackmodel.objects.all()
        return render(request,'administration/viewfeedbackclub.html',{'fdb':c})
    
class managestaff(View):
    def get(self,request):
        c=Staffmodel.objects.all()
        return render(request,'administration/managestaff.html',{'staff':c})
    
class addstaff(View):
    def get(self,request):
        c=Staffmodel.objects.all()
        return render(request,'administration/staffadd.html')
    
    def post(self,request):
        c=staffform(request.POST)
        if c.is_valid():
            reg=c.save(commit=False)
            staff=Loginmodel.objects.create(Username=reg.Email, Password=request.POST['Password'], Usertype='staff')
            reg.LOGINID=staff
            reg.save()
            return redirect('/managestaff') 
class Staffedit(View):
    def get(self,request,id):
        c=Staffmodel.objects.get(id=id)
        return render(request,'administration/staffedit.html',{'editstaff':c})
    def post(self,request,id):
        c=Staffmodel.objects.get(id=id)
        d=staffform(request.POST,instance=c) 
        if d.is_valid():
            d.save()
            return redirect('/managestaff')
        
class staffdel(View):
    def get(self,request,id):
        c=Staffmodel.objects.get(id=id)
        c.delete()
        return redirect('/managestaff')
    
class certificateview(View):
    def get(self, request):
        winners = winnersmodel.objects.select_related('Student_id', 'CLUBID'
        ).prefetch_related('certificatemodel_set')
        return render(
            request,
            'administration/viewcertificates.html',
            {'cv': winners}
        )
class Staffhome(View):
    def get(self,request):
        return render(request,'staff/staffhome.html')
class Verifyclub(View):
    def get(Self,request):
        c=Clubmodel.objects.all()
        return render(request,'staff/clubverify.html',{'vce':c})
    
class Approvedclub(View):
    def get(self,request,id):
        c=Clubmodel.objects.get(login_id=id)  
        print(c)
        c.login_id.Usertype="club"
        c.login_id.save()
        return HttpResponse('''<script>alert("Approval Successfull");window.location='/clubverify'</script>''')
    
class Rejectedclub(View):
    def get(self,request,id):
        c=Clubmodel.objects.get(login_id=id)
        print(c)
        c.login_id.Usertype="rejected"
        c.login_id.save()
        return HttpResponse('''<script>alert("Approval Rejected");window.location='/clubverify'</script>''')
            
class staffeventview(View):
    def get(self,request):
        c=Eventmodel.objects.all()
        return render(request,'staff/staffviewevent.html',{'sev':c})  
class eventrequest(View):
    def get(self,request):
        c=Requestmodel.objects.all()
        return render(request,'staff/vieweventrequest.html',{'erv':c})
class viewcomplaint(View):
    def get(self,request):
        c=Complaintmodel.objects.all()
        return render(request,'staff/viewcomplaint.html',{'scv':c})
class feedbackstd(View):
    def get(self,request):
        c=Feedbackmodel.objects.all()
        return render(request,'staff/viewfeedback.html',{'fbs':c})
class Registration(View):
    def get(self, request):
        return render(request,'club/registration.html')
    def post(self, request):
        c = clubform(request.POST) 
        if c.is_valid():
            reg = c.save(commit=False)
            club = Loginmodel.objects.create(Username=reg.email,Password=request.POST.get('Password'),Usertype='pending')
            reg.login_id = club
            reg.save()
            return HttpResponse(
                "<script>alert('Added');window.location='/'</script>"
            )
        # ✅ VERY IMPORTANT
        return render(request, 'club/registration.html', {
            'form': c
        })
class Clubhome(View):
    def get(self,request):
            return render(request,'club/clubhome.html')
class Amevent(View):
    def get(self, request):
        form = Eventmodel.objects.all()
        return render(request, 'club/addandmanageevent.html',{'form': form})

    def post(self, request): 
        c = Clubmodel.objects.get(login_id=request.session['user_id'])
        form = Eventform(request.POST, request.FILES) 
        print(form)
        if form.is_valid():
            event = form.save(commit=False)  
            event.club_id = c
            event.save()
            return redirect('/addandmanageevent')
        
class Editevent(View):
    def get(self,request,id):
        c=Eventmodel.objects.get(id=id) 
        return render(request,'club/eventedit.html',{'event':c})
    def post(self,request,id):
        c=Eventmodel.objects.get(id=id)
        d=Eventform(request.POST,request.FILES,instance=c)
        if d.is_valid(): 
            d.save()
            return redirect('/addandmanageevent')
class Deleteevent(View):
    def get(self,request,id):
        c=Eventmodel.objects.get(id=id)
        c.delete()
        return redirect('/addandmanageevent')
class eventverify(View):
    def get(self,request):
        obj = Requestmodel.objects.all()
        print(obj,'***********************')
        return render(request, 'club/vieweventrequestandverify.html', {'form':obj})
    
class Approveevent(View):
    def get(self,request,id):
        c=Requestmodel.objects.get(id=id)
        c.Status="Approved"
        c.save()
        return HttpResponse('''<script>alert("Approval Successfull");window.location='/vieweventrequestandverify'</script>''')
    
class Rejectevent(View):
    def get(self,request,id):
        c=Requestmodel.objects.get(id=id)
        c.Status="rejected"
        c.save()
        return HttpResponse('''<script>alert("Approval Rejected");window.location='/vieweventrequestandverify'</script>''')

class notification(View):
    def get(self,request):
     c=Notificationmodel.objects.all()
     return render(request,'club/sendnotificationpage.html',{'message':c})
 
    def post(self,request):
        c=Clubmodel.objects.get(login_id=request.session['user_id'])
        message=Notificationform(request.POST)
        if message.is_valid():
            d=message.save(commit=False)
            d.CLUBID=c
            d.save() 
            return redirect('/sendnotificationpage')
        

class eventgallery(View):
    def get(self,request):
        c=Eventmodel.objects.all()  
        return render(request,'club/eventgallery.html',{'ceg':c})
    
class clubviewcom(View):
    def get(self,request):
        c=Complaintmodel.objects.all()
        return render(request,'club/viewcom.html',{'cvc':c})
    
class clubfeedbackview(View):
    def get(self,request):
        c=Feedbackmodel.objects.all()
        return render(request,'club/viewfeedback.html',{'cfv':c})
    

class winners(View):
    
    def get(self, request):
        approved_students = Requestmodel.objects.filter(Status='Approved')
        winners_list = winnersmodel.objects.all()
        events = Eventmodel.objects.all()
        form = winnersform()

        return render(request, 'club/addandmanagewinners.html',{
            'ep': approved_students,
            'd': events,
            'win': winners_list,
            'form': form
        })

    def post(self, request):
        form = winnersform(request.POST)

        if form.is_valid():
            winner = form.save(commit=False)

            club = get_object_or_404(
                Clubmodel,
                login_id=request.session.get('user_id')
            )

            winner.CLUBID = club
            winner.save()

            return redirect('winners')

        # If form invalid
        approved_students = Requestmodel.objects.filter(Status='Approved')
        winners_list = winnersmodel.objects.all()
        events = Eventmodel.objects.all()

        return render(request, 'club/addandmanagewinners.html', {
            'ep': approved_students,
            'd': events,
            'win': winners_list,
            'form': form
        })
class certificates(View):

    def get(self, request, id):
        winner = get_object_or_404(winnersmodel, id=id)
        return render(request, 'club/addandmanagecertifications.html', {
               'winner': winner,
            'student_name': winner.Student_id.fullname,
            'event_name': winner.Eventid.Eventname,
            'position': winner.position,
            'event_date': winner.Eventid.Date
        })

    def post(self, request, id):
        winner = get_object_or_404(winnersmodel, id=id)
        image = request.FILES.get('certificate_image')

        if image:
            Certificatemodel.objects.create(
                winner=winner,
                certificate=image
            )

        return redirect('winners')


    
    
            
    
    
    
    
    


    
    
              
        
       