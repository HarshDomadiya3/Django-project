from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_view, name='showform'),
    path('show/', views.show_students, name='show_students'),
    path('update/<int:id>/', views.update_student, name='update_student'),
    path('delete/<int:id>/', views.delete_student, name='delete_student'),
]
