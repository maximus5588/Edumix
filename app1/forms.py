from django import forms
from .models import*
from django.forms import ModelForm
 

# class StudentForm(forms.ModelForm):
#     class Meta:
#         model=student
#         fields='__all__'

class loginForms(forms.ModelForm):
    class Meta:
        model=login
        fields=[
            'email',
            'password'
        ]
        labels={
            'email': 'Enter your email',
            'password':'Enter your password'
        }


class userForms(forms.ModelForm):
#for field not in database but in form
    confirm_password=forms.CharField(widget=forms.PasswordInput())
    class Meta:
        model=registration
        fields='__all__'

        labels={
            'name': 'name',
            'phone':'phone',
            'email':'email',
            'password':'Create Password',

        }
    # clean functions are used to validate.(for adding extra validations we use clean)
    def clean_confirm_password(self):
        cpwd = self.cleaned_data.get('confirm_password')
        pwd=self.cleaned_data.get('password')
        if cpwd!=pwd:
           raise forms.ValidationError('password doesnot matching!') 
        return pwd
    def clean_email(self):
        email = self.cleaned_data['email']
        if login.objects.filter(email=email).exists():
            raise forms.ValidationError('This email address is already in use.')
        return email


class teacherForms(forms.ModelForm):
#for field not in database but in form
    confirm_password=forms.CharField(widget=forms.PasswordInput())
    class Meta:
        model=teacher
        fields='__all__'

        labels={
            'name': 'name',
            'phone':'phone',
            'email':'email',
            'password':'Create Password',
            
        }
        

class courseForms(forms.ModelForm):
    class Meta:
        model=course
        fields=[
            'name',
            'price',
            'courseimage'
        ]
        labels={
            'name': 'Add Course',
            'price': 'Price in INR',
            'courseimage':'Add Course Icon'
        }


class liveForms(forms.ModelForm):
    class Meta:
        model=livesession
        fields=[
            'title',
            'time',
            'link',
        ]
        labels={
            'title': 'Add title',
            'time': 'Add Meeting Time',
            'link': 'Add Meeting Link',
        }


class catForms(forms.ModelForm):
    class Meta:
        model=category
        fields=[
            'name',
            'catimage'
            
            
        ]
        labels={
            'name': 'Add Category',
            'catimage':'Add category Icon'
        }

class videoForms(forms.ModelForm):
    class Meta:
        model=video_upload
        fields=[
            'title',
            'description',
            'videofile',
            'thumbnail'
            
            
        ]
        labels={
            'name': 'Add title',
            'description':'Add description',
            'video':'Add video',
            'thumbnail':'Add Thumbnail',


        }      
class feedbackForms(forms.ModelForm):
    class Meta:
        model=feedbacks
        fields=[
            'name',
            'email',
            'feedbacks'
        ]
        labels={
            'name': 'Enter Your Name',
            'e-mail': 'Enter Your E-mail',
            'feedbacks':'Enter Your Feedback'
        }
