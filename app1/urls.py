from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    # path('showstudent',views.showstudent,name="showstudent"),
    # path('savestudent',views.savestudent,name="student"),
    # path('editstudent/<int:id>/', views.editstudent, name="editstudent"),
    # path('allstudent',views.allstudent,name="allstudent"),
    path('',views.index,name='index'),
    path('about',views.about),
    path('login', views.logins,name='login'),
    path('register',views.userregisters,name='register'),
    path('teacherreg',views.teacherreg,name='teacherreg'),
    path('teacher',views.teacherhome,name='teacherhpme'),
    path('admindash',views.admindash,name='admindash'),
    path('course',views.coursedisplay,name='course'),
    path('addcourse',views.addcourse,name='addcourse'),
    path('addcat',views.addcat,name='addcat'),
    path('video',views.video,name='video'),
    path('videoplayer/<int:id>',views.videoplayer,name='videoplayer'),
    path('thumbnail',views.thumbnail,name='thumbnail'),
    path('viewteachers',views.viewteachers,name='thumbnail'),
    path('teacherdash',views.teacherdash),
    path('managefeedback',views.managefeedback),
    path('managecourse',views.managecourse),
    path('managecategory',views.managecategory),
    path('manageteacher',views.manageteacher),
    path('managevideo',views.managevideo),
    path('teacherhome',views.teacherhome),
    path('contact',views.contact),
    path('profile',views.profile),
    path('editprofile',views.editprofile),
    path('feedback',views.feedback),
    path('teacherprofile',views.teacherprofile),
    path('addlive',views.addlive),
    path('live',views.viewlive),
    path('managelive',views.managelive),
    path('viewactivelive',views.viewactivelive),
    path('removemeet/<int:id>',views.removemeet,name='removemeet'),
    path('peer',views.peer),
    path('indexcourse',views.indexcourse,name='indexcourse'),
    path('payment/', views.payment, name='payment'),






    ]