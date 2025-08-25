from django.shortcuts import render
from django.http import HttpResponse
from .forms import *
from .models import *
from django.shortcuts import redirect #render mod

# def showstudent(request):
#     form=StudentForm()
#     return render(request,'student.html',{'form':form})

# def savestudent(request):
#     form=StudentForm(request.POST)
#     if form.is_valid():
#         form.save()
#     return render(request,'student.html')


# def editstudent(request,id):
#     if(request.method=="GET"):
#         obj=student.objects.get(id = id)
#         form=StudentForm(instance=obj)
#         request.session.studentid=id
#         return render(request,"editstudent.html",{'form':form})
#     else:
#         obj=student.objects.get(id = id)
#         form=StudentForm(request.POST,instance=obj)

#         if form.is_valid():
#             form.save()
#         return render(request,"allstudent.html")
    
# def allstudent(request):
#     obj=student.objects.all()

#     return render(request,"allstudent.html",{'student':obj})

def index(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')

def teacherdash(request):
    return render(request,'teacherdash.html')

def teacherhome(request):
    return render(request,'teacher.html')

def logins(request):
    form=loginForms()    
    email = request.POST.get('email')
    password = request.POST.get('password')
    print(email)
    print(password)
    if login.objects.filter(email=email,password=password).exists():
        print("insiden login exist")
        userdetail=login.objects.get(email=email,password=password)
        if(userdetail.keyuser=='1'):
            return render(request, 'admindash.html')
        elif(userdetail.keyuser=='student'):
            print("inside parent")
            parentobj=registration.objects.get(email=email)
            request.session['userid']=parentobj.id
            obj=course.objects.all()
            obj1=category.objects.all()
            return render(request,'course.html',{'course':obj,'cat':obj1})
        elif(userdetail.keyuser=='teacher'):
            print("inside teacher")
            teacherobj=teacher.objects.get(email=email)
            request.session['teacherid']=teacherobj.id
            return render(request, 'teacherdash.html')
        else:
            return render(request, 'index.html')
    else:
        print("no match")
        return render(request, 'login.html',{'form':loginForms})
    
def userregisters(request):
    if request.method=="GET":
        form=userForms()
        return render(request,'register.html',{'form':form})
    else:
        form=userForms(request.POST)
        print(form.errors)
        print("inside post")
        if form.is_valid():
            email=form.cleaned_data['email']
            password=form.cleaned_data['password']
            form.save()
            keyuser="student"
            logindata=login(email=email,password=password,keyuser=keyuser)
            logindata.save()
            #return render(request, 'login.html',{'form':loginForms})
            return redirect('login')
        return render(request,'register.html',{'form':form})


def teacherreg(request):
    if request.method=="GET":
        form=teacherForms()
        return render(request,'teacherreg.html',{'form':form})
    else:
        form=teacherForms(request.POST)
        print(form.errors)
        print("inside post")
        if form.is_valid():
            email=form.cleaned_data['email']
            password=form.cleaned_data['password']
            form.save()
            keyuser="teacher"
            logindata=login(email=email,password=password,keyuser=keyuser)
            logindata.save()
            return render(request, 'login.html',{'form':loginForms})
            #return redirect('login')
        return render(request,'teacherreg.html',{'form':form})


def admindash(request):
    return render(request,'admindash.html')

def live(request):
    return render(request,'live.html')




def addlive(request):
    if request.method=="GET":
        forms=liveForms()
        return render(request,'addlive.html',{'form':forms})
    else:
        form=liveForms(request.POST)
        print("inside post")
        id=request.session['teacherid']

        print (form.errors)
        if form.is_valid():
            obj=form.save(commit=False)
            obj.teacherid_id=id
            obj.save()
            forms=liveForms()
            return render(request, 'addlive.html',{'form':forms})
        forms=liveForms()
        return render(request,'addlive.html',{'form':forms})


def teacherprofile(request):
    return render(request,'teacherprofile.html')


def coursedisplay(request):
    obj=course.objects.all()
    obj1=category.objects.all()
    return render(request,'course.html',{'course':obj,'cat':obj1})



def addcat(request):
    if request.method=="GET":
        form=catForms()
        return render(request,'addcat.html',{'form':catForms})
    else:
        form=catForms(request.POST,request.FILES)
        print("inside post")
        print (form.errors)
        if form.is_valid():
            form.save()
        
            return render(request, 'addcat.html',{'form':catForms})
        return render(request,'addcat.html',{'form':form})
    

def addcourse(request):
    if request.method=="GET":
        form=courseForms()
        return render(request,'addcourse.html',{'form':courseForms})
    else:
        form=courseForms(request.POST,request.FILES)
        print("inside post")
        print (form.errors)
        if form.is_valid():
            form.save()
        
            return render(request, 'addcourse.html',{'form':courseForms})
        return render(request,'addcourse.html',{'form':form})
 
def video(request):
    if request.method=="GET":
        form=videoForms()
        return render(request,'video.html',{'form':videoForms})
    else:
        form=videoForms(request.POST,request.FILES)
        print("inside post")
        print (form.errors)
        if form.is_valid():
            form.save()
        
            return render(request, 'video.html',{'form':videoForms})
        return render(request,'video.html',{'form':form})

def videoplayer(request,id):
    obj=video_upload.objects.get(id=id)
   
    return render(request,'videoplayer.html', {'video': obj})
 
def thumbnail(request):
    obj=video_upload.objects.all()
   
    return render(request,'thumbnail.html',{'video': obj})

 
def viewteachers(request):
    tchr=teacher.objects.all()
   
    return render(request,'viewteachers.html',{'tchrs':tchr})

def managefeedback(request):
    fb=feedbacks.objects.all()
    return render(request,'managefeedback.html',{'fee':fb})

def managecourse(request):
    pf=course.objects.all()
    return render(request,'managecourse.html',{'crs':pf})

def managecategory(request):
    dh=category.objects.all()
    return render(request,'managecat.html',{'cat':dh})

def manageteacher(request):
    obj1=teacher.objects.all()
    return render(request,'manageteacher.html',{'tchrs':obj1})

def managevideo(request):
    vf=video_upload.objects.all()
    return render(request,'managevideo.html',{'vid':vf})

def contact(request):
    return render(request,'contact.html')

def profile(request):
    return render(request,'profile.html')

def editprofile(request):
    return render(request,'editprofile.html')



def feedback(request):
    if request.method=="GET":

        form=feedbackForms()
        return render(request,'feedback.html',{'form':feedbackForms})
    else:
        form=feedbackForms(request.POST)
        print("inside post")
        print (form.errors)
        if form.is_valid():
            obj=form.save(commit=False)
            obj.std_id_id=request.session['studentid']
            obj.save()
            form.save()
            form=feedbackForms()
            return render(request, 'feedback.html',{'form':feedbackForms})
        form=feedbackForms()
        return render(request,'feedback.html',{'form':form})



def viewlive(request):
    obj=livesession.objects.all()
   
    return render(request,'live.html',{'linkview':obj})

def viewactivelive(request):
    obj=livesession.objects.all()
   
    return render(request,'viewactivelive.html',{'linkview':obj})


def managelive(request):   
    return render(request,'managelive.html')

def removemeet(request,id):
    livesession.objects.filter(id=id).delete()
    obj=livesession.objects.all()
    return render(request, 'viewactivelive.html',{'linkview':obj})

def peer(request):
    return render(request,'peer.html')

def indexcourse(request):
    obj=course.objects.all()
    obj1=category.objects.all()
    return render(request,'indexcourse.html',{'course':obj,'cat':obj1})
    #return render(request,'indexcourse.html')

def payment(request):
    return render(request,'payment.html')