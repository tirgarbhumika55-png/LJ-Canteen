from django.contrib.auth.models import User
from django.shortcuts import render,redirect
from Admin.models import ADMIN_table
from Login_register.models import FOOD
from Login_register.models import User_info
import pandas as pd
from django.contrib.auth import authenticate,login,logout
from django.http import HttpResponse,JsonResponse
from datetime import datetime
from django.contrib import messages
from Admin.models import *

from django.core.mail import send_mail,EmailMultiAlternatives
 
# Create your views here.

def admin_page(request):
  
  return render(request,'admin_login.html')  

def admin_login(request):
    if request.method == 'POST':
        email = request.POST.get('your_gmail')
        password = request.POST.get('your_pass')
  
        user = ADMIN_table.objects.get(ADMIN_email=email)

        if user.ADMIN_password == password:
            return redirect('/dashboard')
        else:
            messages.error(request," Try ! Again ...Something was Wrong 😅")
            return redirect("/admin_login")
    else: 
        messages.error(request," Enter the email and password !")
      
    return render(request,'admin_login.html')



        
         

def Admin(request):
  
  return render(request,'dashboard.html')

def new_user(request):
  
  text = User_info.objects.all()
  
  if request.method == 'GET':
     search_User=request.GET.get('search_User')
     if search_User!=None:
        text = User_info.objects.filter(name=search_User)
  context={'USER_data':text} 
  return render(request,'User.html',context)

def HOME_admin(request):
   
  return render(request,'admin_home_page.html')

def tree_in_one(request):
   text = FOOD.objects.all()
   context={'FOOD_DATA':text} 
   return render(request,'tree_in_one.html',context)

def Tree_in_two(request):
   text = FOOD.objects.all()
   context={'FOOD_DATA':text} 
   return render(request,'Tree_in_two.html',context)

def FOODS_req(request):
    if request.method == 'POST':
         
            
        food_name = request.POST.get('food_name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        discont = request.POST.get('discont')
        image = request.FILES['image']
        QRCODE = request.FILES['QRCODE']
        FOOD_code = request.POST.get('FOOD_code')
        brand = request.POST.get('brand')
        date= datetime.now()
        Foods = FOOD(name=food_name,price=price,FOOD_code=FOOD_code,image=image,description=description,discont=discont,date=date,brand=brand,QR=QRCODE)
        Foods.save()
        return redirect('dashboard/FOODS')

def FOODS(request):
   text = FOOD.objects.all()
   context={'FOOD_DATA':text} 
   return render(request,'FOODS.html',context)

def FOOD_delete(request, id):
   FOOD_deletes = FOOD.objects.get(id=id)
   delete_done =FOOD_deletes.delete()
   if delete_done is None:
             messages.error(request,"<p style=color:darkred>  Try ! Again ...Something was Wrong 😅</p>")
   else:
      messages.success(request," 😄 data delete succsessful!")
   return redirect('FOODS')

def Account_dashboard(request):
  text = ADMIN_table.objects.all()
  if request.method == 'GET':
     Admin_search=request.GET.get('search_admin')
     if Admin_search!=None:
        text = ADMIN_table.objects.filter(ADMIN_email__icontains=Admin_search)
      
  context={'ADMIN_DATA':text}  
  return render(request,"Account_dashboard.html",context)


def Admin_insert(request):
     if request.method=='POST':
        Admin_name =request.POST.get('Admin_name')
        Admin_email_=request.POST.get('Admin_email')
        Admin_password_=request.POST.get('Admin_password')
        date= datetime.now()

        
        Admin_data=ADMIN_table(ADMIN_name=Admin_name,ADMIN_email=Admin_email_,ADMIN_password=Admin_password_,date=date) 
        Admin_data.save()
        return redirect('dashboard/Account_dashboard')
        
def delete_admin(request, id):
   Admin_deletes = ADMIN_table.objects.get(id=id)
   delete_done =Admin_deletes.delete()
   if delete_done is None:
             messages.error(request,"<p style=color:darkred>  Try ! Again ...Something was Wrong 😅</p>")
   else:
      messages.success(request," 😄 data delete succsessful!")
   return redirect('/dashboard/Account_dashboard')
        

def UPdate(request,id):
    Admin_deletes = ADMIN_table.objects.get(id=id)
    return render(request,"update.html",{'ADMIN_DATA':Admin_deletes})
   

def update_food_info(request,id):
    FOOD_deletes = FOOD.objects.get(id=id)
     
    return render(request,"FOOD_UPDATE.html",{'ADMIN_DATA':FOOD_deletes})

def FOOD_update(request,id):
    name =request.POST.get('f_name_u')
    description=request.POST.get('f_description_u')
    Brand=request.POST.get('f_brand_u')
    price =request.POST.get('f_price_u')
    discont=request.POST.get('f_discont_u')
    FOOD_code=request.POST.get('f_FOOD_code_u')
    image=request.FILES.get('f_image_u')
    QR = request.FILES.get('f_QRCODE_u')
    if image is None:
            messages.error(request,"data is Not Update ! IMG pro")
    up_date=FOOD.objects.get(id=id)
   
    if QR is None:
            messages.error(request,"data is Not Update ! QR pro")
    up_date=FOOD.objects.get(id=id)
      
    up_date.name=name
    up_date.price=price
    up_date.FOOD_code=FOOD_code
    up_date.image=image
    up_date.QR=QR
    up_date.description=description
    up_date.discont=discont
    up_date.brand=Brand
    up_date_data=up_date.save()
    if up_date_data:
             messages.error(request," data is Not Update ! 😶")
    else:
      messages.success(request," 😄 data Update succsessful!")
    
    return redirect('FOODS')

def update_admin_info(request,id):
    up_name =request.POST.get('up_name')
    up_email=request.POST.get('up_email')
    up_password=request.POST.get('up_password')
    up_date=ADMIN_table.objects.get(id=id)
    up_date.ADMIN_name=up_name
    up_date.ADMIN_email=up_email
    up_date.ADMIN_password=up_password
    up_date_data=up_date.save()
    if up_date_data:
             messages.error(request," data is Not Update ! 😅")
    else:
      messages.success(request," 😄 data Update succsessful!")
    
    return redirect('/dashboard/Account_dashboard')


def autosuggest(request):
   value = request.GET.get('term')
   dbdata = ADMIN_table.objects.filter(ADMIN_email__icontains=value)
   mylist = ['']
   mylist += [x.ADMIN_email for x in dbdata]
   return JsonResponse(mylist,safe=False)


def autosuggest_user(request):
   value = request.GET.get('term')
   dbdata = User_info.objects.filter(name__icontains=value)
   mylist = ['']
   mylist += [x.name for x in dbdata]
   return JsonResponse(mylist,safe=False)

def Email_home(request):
   text = ADMIN_table.objects.all()
   if request.method == 'GET':
     Admin_search=request.GET.get('search_admin_email')
     if Admin_search!=None:
        text = ADMIN_table.objects.filter(ADMIN_email__icontains=Admin_search)
      
   context={'ADMIN_DATA':text} 
   return render(request,'EMAIL_SENDER.html',context)

def EMAIL_SENDER(request):
   
      to_emails = request.POST.get('TO').split(',')
      
      to_emails = [email.strip() for email in to_emails]  # remove leading and trailing spaces

      text = request.POST.get('content')
      text= """<!DOCTYPE html><head><meta charset="UTF-8">
       <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <td align="center" style="padding: 20px;">
                <table border="0" cellpadding="0" cellspacing="0" width="800" style="background-color: #ffffff; border-radius: 8px; box-shadow: 0 0 15px rgba(0, 0, 0, 0.1);">
                    <!-- Header -->
                    <tr>
                        <td align="center" style="padding: 20px; background-color:lightblue; color:white; border-top-left-radius: 8px; border-top-right-radius: 8px;">
                            <img src="https://ljku.edu.in/web/image/res.company/1/logo" style="position:revert;width:200px;margin-left:700px;">
                            <h1 style="margin: 0; font-size: 24px;color: black;font-family: cursive;">LJ CANTEEN</h1>
                           <p style="text-align: left; ">L J Institute Of Management Studies Computer Building, Makarba, Ahmedabad, Sarkhej-Okaf, Gujarat 380054</p>
                              </td></tr><tr>
                        <td style="padding: 20px;">
                            <p>14/10/2004</p>
                           <p>
              """+ text + """
              
                           </p>
                        </td>
                    </tr>
                      <tr>
                        <td align="center" style="padding: 20px; background-color: #f1f1f1; border-bottom-left-radius: 8px; border-bottom-right-radius: 8px;">
                              <p style="margin: 0; font-size: 12px; color: #999999;">
                                 &copy; 2024 Your Company. All rights reserved.
                              </p>

                              <p style="text-align: left;font-size: 13px;color: gray;">MO:8401985439</p><a href="mailto:baradmahipatg@gamil.com?subject=Meeting Request">
                              <p style="text-align: right;font-size: 13px;color: gray;">baradmahipatg@gmail.com</p></a>
                              <a href="localhost:8000/" style="color: #0044cc; text-decoration: none; font-size: 12px;">Visit our website</a>
                           </td>
                                 </tr>
                              </table>
                           </td>
                           </tr>
                        </table>
                           </body>
                           </html>
                           """
      email = "baradmahipatg@gmail.com"
      subject = request.POST.get('subject')

      email_sendind = EmailMultiAlternatives(subject, text, email, to_emails)
      email_sendind.content_subtype = 'html'
    
      try:
         email_sendind.send()
         messages.success(request,"Email Send Succsessful!")
         
      except Exception as e:
         # handle the exception
         messages.error(request,"<p style=color:darkred>  Try ! Again ...Something was Wrong 😅</p>")
         print(f"Error sending email: {e}")
         return redirect('/Email_home')
      
      return redirect('/Email_home')  # redirect to a different URL

def export_data_from_exce(request):
    Food = FOOD.objects.all()
 
    data=[]
    for texts in Food :
      data.append({
         "name" :texts.name,
         "price":texts.price,
         "FOOD_code":texts.FOOD_code,
         "image":texts.image,
         "description":texts.description,
         "discont":texts.discont,
         "brand":texts.brand,
         "QR" :texts.QR,
      })
    done = pd.DataFrame(data).to_excel('Food.xlsx')
    if done!=None:
        messages.success(request,"Download successfully !")
  
    return JsonResponse({
        'status':200
    })
   
# def careate_db(file_path):
#     df = pd.read_csv(file_path, delimiter=',')
 
    
#     list_of_csv = [list(row) for row in df.values] 

#     for l in list_of_csv :
#       person.objects.create({
#          "name" :l[1],
#          "price":l[2],
#          "FOOD_code":l[3],
#          "image":l[4],
#          "description":l[5],
#          "discont":l[6],
#          "brand":l[7],
#          "QR" :l[8],
#       })

def up_ex(request):
    if request.method == "POST":
        file = request.FILES['file_ex']
        
        obj=File.objects.create(file = file)
      #   careatedb(obj.file)
    return render(request,'csvfile.html')
 
