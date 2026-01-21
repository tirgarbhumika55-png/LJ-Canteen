import django.db

from django.shortcuts import render,redirect
from django.http import HttpResponse
from Login_register.models import User_info
from Login_register.models import FOOD
from datetime import datetime
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.paginator import Paginator
from django.contrib.auth import authenticate,login,logout

 
# Create your views here.

 
def page_not_found401(request):
  return render(request,'404.html',{})

def ADD_TO_FOOD(request,id):
  FOODS = FOOD.objects.get(id=id)
   
  return render(request,'ADD_TO_FOOD.html',{'FOODS':FOODS})

def home(request):
  text = FOOD.objects.all()
  Paginator_ = Paginator(text,8)
  pagenum = request.GET.get('page')
  ServiceDatafinal=Paginator_.get_page(pagenum)
  totle_page = Paginator_.num_pages
  FOOD_DATA_earch = FOOD.objects.all()
  if request.method == 'GET':
     search_User = request.GET.get('search_watch')
     if search_User!=None:
        FOOD_DATA_earch = FOOD.objects.filter(name__icontains=search_User)
     else:
        FOOD_DATA_earch = FOOD.objects.all()
        print('else')
    
   
  
  
  context={'FOOD_DATA':ServiceDatafinal,'food':FOOD_DATA_earch,'last':totle_page,
           "num_of_page":[n+1 for n in range(totle_page)]}
  


  return render(request,'home.html',context)

def login_register(request):
  return render(request,'welcome.html')
 
def login_(request):
     if request.method=='POST':
        username=request.POST.get('login_username')
        password=request.POST.get('login_password')
        user= authenticate(request,username=username,password=password)
        if user is None:
            
            
            messages.error(request,"Invalid Email or Password ! 🤖  -login")
            return render(request,'welcome.html')
        else: 
            login(request, user)
            sesson =  request.session['User'] = username
            if sesson:
               print('yes')
            messages.success(request, f'{user.username}! You have been logged in')

            return redirect('home')

def change_password_done(request):
 
  return render(request,'change_password.html')


def style(request):
  text = FOOD.objects.all()
  
  
  
  FOOD_DATA_earch = FOOD.objects.all()
   
     

  context={'food':FOOD_DATA_earch }
  return render(request,'style.html',context)

def Contact(request):

  return render(request,'Contact.html')


def logout_buuton(request):
   logout(request)
   messages.success(request,f'! You have been logout ')
   print(request.user.is_authenticated)
   return redirect('/')

def register_form(request):
  if request.method=='POST':
      name=request.POST.get('name')
      Email=request.POST.get('email')
      password=request.POST.get('password')
      password_2=request.POST.get('password_2')
      date= datetime.now()
      name_length=len(name)
       
       
      if name and Email  and password  and password_2:
        
      
            if  name_length<= 6:
              messages.error(request,"Name should be more than 6 characters !")
            else:
              if Email[0].isalpha() and name[0].isalpha():
                if (Email[-4] == ".") ^ (Email[-3] == "."):
                  if User_info.objects.filter(name=name).exists():
                    messages.error(request,"User Name already exists !")
                  else:
                    
                    if User_info.objects.filter(email=Email).exists():
                        messages.error(request,"Email already exists !")
                    else:
                      
                        if password==password_2:
                              data_1=User_info(name=name,email=Email,password=password,date=date) 
                              data_1.save()
                              myuser=User.objects.create_user(name,Email,password)
                              myuser.save()
                              login(request,myuser)

                              if myuser is None:
                                  pass
                              else:
                                                                 
                                messages.success(request,"User created success !")
                                
                              return redirect('/')
                        else:
                          messages.error(request,"Password Must have same !")   
                else:
                  messages.error(request,"Email Have .com or .net or .in or.edu !")                          
              else:
                messages.error(request,"Email And name should start with a letter !")
     
      else:
         messages.error(request,"<p style=color:yellow>😶 Please fill all the fields !</p>")
      return render(request,'welcome.html')   