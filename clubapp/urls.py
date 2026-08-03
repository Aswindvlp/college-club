
from django.contrib import admin
from django.urls import path,include

from.views import *

urlpatterns = [
path('',Login.as_view(),name='login'),
path('adminhome',AdminHome.as_view(),name='adminhome'),
path('viewclubs',club.as_view(),name='viewclubs'),
path('studentsview',student.as_view(),name='studentsview'),  
path('viewevent',admineventview.as_view(),name='viewevent'),
path('viewcomplaints',complaint.as_view(),name='viewcomplaints'),
path('Replayview/<int:id>',Replayview.as_view(),name='Replayview'),
path('viewfeedbackclub',feedback.as_view(),name="viewfeedbackclub"),
path('viewcertificates',certificateview.as_view(),name='viewcertificates'),
path('managestaff',managestaff.as_view(),name='managestaff'),
path('staffadd',addstaff.as_view(),name='staffadd'), 
path('staffedit/<int:id>',Staffedit.as_view(),name='staffedit'),         
path('deletesatff/<int:id>',staffdel.as_view(),name='deletesatff'),
path('staffhome',Staffhome.as_view(),name='staffhome'),
path('clubverify',Verifyclub.as_view(),name='clubverify '),
path('Approvedclub/<int:id>',Approvedclub.as_view(),name='Approvedclub'),
path('Rejectedclub/<int:id>',Rejectedclub.as_view(),name='Rejectedclub'),
path('staffviewevent',staffeventview.as_view(),name='staffviewevent'), 
path('vieweventrequest',eventrequest.as_view(),name='vieweventrequest'),
path('viewcomplaint',viewcomplaint.as_view(),name='viewcomplaint'),
path('viewfeedback',feedbackstd.as_view(),name='viewfeedback'),
path('registration',Registration.as_view(),name='registration'),
path('clubhome',Clubhome.as_view(),name='clubhome'),
path('addandmanageevent',Amevent.as_view(),name='addandmanageevent'),
path('eventedit/<int:id>',Editevent.as_view(),name='eventedit'),
path('eventdelete/<int:id>',Deleteevent.as_view(),name='eventdelete'),
path('vieweventrequestandverify',eventverify.as_view(),name='vieweventrequestandverify'),
path('Approveevent/<int:id>',Approveevent.as_view(),name='Approveevent'),
path('Rejectevent/<int:id>',Rejectevent.as_view(),name='Rejectevent'),
path('sendnotificationpage',notification.as_view(),name='sendnotificationpage'),
path('eventgallery',eventgallery.as_view(),name='eventgallery'), 
path('addandmanagewinners/', winners.as_view(), name='winners'),
path('addandmanagecertifications/<int:id>/', certificates.as_view(), name='certificates'),
path('viewcom',clubviewcom.as_view(),name='viewcom'),
path('viewfeedback',clubfeedbackview.as_view(),name='viewfeedback'),


]
