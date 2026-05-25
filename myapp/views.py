from django.shortcuts import render,redirect
from django.views.generic import View
from myapp.forms import SignUpForm,SignInForm
from myapp.models import User
from django.contrib.auth import authenticate,login,logout
from django.core.mail import send_mail


def sent_otp(user_instance):

    user_instance.generate_otp()
    
    send_mail(

    "django auth test",
    user_instance.otp,
    "aneesh4463@gmail.com",
    [user_instance.email],
    fail_silently=False,
)
    


class SignUpView(View):

    def get(self,request,*args,**kwargs):

        form_instance=SignUpForm()

        return render(request,"signup.html",{"form":form_instance})
    

    def post(self,request,*args,**kwargs):

        form_data=request.POST

        form_instance=SignUpForm(form_data)

        if form_instance.is_valid():

            user_instance=form_instance.save(commit=False)

            user_instance.is_active=False

            user_instance.save()

            sent_otp(user_instance)

            return redirect("verify-otp")
        
        else:

            return render(request,"signup.html",{"form":form_instance})


class OtpVerifyView(View):

    def get(self,request,*args,**kwargs):

        return render(request,"verify_otp.html")
    
    def post(self,request,*args,**kwargs):

        form_data=request.POST

        otp=form_data.get("otp")

        try:

            user_instance=User.objects.get(otp=otp)

            user_instance.is_verified=True

            user_instance.is_active=True

            user_instance.otp=None

            user_instance.save()

            return redirect('sign-in')
        
        except:

            return render(request,"verify_otp.html")
        

class SignInView(View):

    def get(self,request,*args,**kwargs):

        form_instance=SignInForm()

        return render(request,"signin.html",{"form":form_instance})
    
    def post(self,request,*args,**kwargs):

        form_data=request.POST

        form_instance=SignInForm(form_data)

        if form_instance.is_valid():

            data=form_instance.cleaned_data

            uname=data.get("username")

            pswd=data.get("password")

            user_instance=authenticate(request,username=uname,password=pswd)

            if user_instance:

                login(request,user_instance)

                return redirect('index')
            
            else:

                return render(request,"signin.html",{"form":form_instance})
    

class IndexView(View):

    def get(self,request,*args,**kwargs):

        return render(request,"index.html")
    
class SignOutView(View):

    def get(self,request,*args,**kwargs):

        logout(request)

        return redirect('sign-in')




