"""
URL configuration for Lj_canteen project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from Login_register.views import *
from Admin.views import *
from Admin.TEMPLATES import *
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
urlpatterns = [
    # admin page
    path('admin/', admin.site.urls),
    path('dashboard/',Admin),
    path('EMAIL_SENDER/',EMAIL_SENDER,name="EMAIL_SENDER"),
    path('Email_home/',Email_home),
    path('admin_home_page',HOME_admin),
    path('dashboard/Account_dashboard',Account_dashboard),
    path('ADD_TO_FOOD/<int:id>/',ADD_TO_FOOD,name="ADD_TO_FOOD"),

    path('',login_register),    
    path('page_not_found',page_not_found401,name='404'),
    path('welcome/',login_register,name='welcome') ,
    path('register-info/',register_form,name='register_form') , #  regitation
    path('Account_dashboard',Admin_insert,name='Account_dashboard') ,
    path('admin_delete/<int:id>/', delete_admin, name='admin_delete'),
    path('update/<int:id>/', UPdate, name='update'  ),
    path('admin_update/<int:id>/',update_admin_info, name='admin_update'),
    path('new_user',new_user,name='new_user'),
    path('autosuggest',autosuggest,name='autosuggest'),
    path('autosuggest_user',autosuggest_user,name='autosuggest_user'),
    path('Food_infi',FOODS_req,name='Food_infi'),
    path('dashboard/FOODS',FOODS,name='FOODS'),
    path('FOOD_delete/<int:id>/', FOOD_delete, name='FOOD_delete/'),
    path('tree_in_one', tree_in_one, name='tree_in_one'),
    path('Tree_in_two',Tree_in_two,name='tree_in_two') ,   


    path('admin_login',admin_login,name="admin_login"),
    path('admin_page',admin_page,name="admin_page"),
    path('change_password/',auth_views.PasswordChangeView.as_view(success_url='/home')),
    path('password-change/',change_password_done),
    path('up_ex',up_ex,name="up_ex"),
    # path('careate_db',careate_db,name='careate_db'),


    path('style',style,name='style'),
    path('Contact',Contact,name='Contact'),
    path('dashboard/export_data_from_exce',export_data_from_exce,name='export_data_from_exce'),
    path('logout_buuton',logout_buuton,name='logout_buuton'),
    path('update_food_info/<int:id>/', update_food_info, name='update_food_info'  ),
    path('FOOD_update_/<int:id>/',FOOD_update, name='FOOD_update_'),
    path('login-Continue',login_,name='login_'),
    path('home',home,name='home')
    
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)
 