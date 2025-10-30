from django.urls import path,include
from .import views 
urlpatterns = [
    path("",views.Register_page,name="register"),
    path("register/",views.User_register,name="user_register"),
    path("login/",views.Login_page,name="login"),
    path("login_user/",views.Login_user,name="login_user"),
]