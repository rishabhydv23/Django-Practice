from django.urls import path, re_path
from . import views

urlpatterns = [

    path('home/', views.home),
    path('about/', views.about),
    path('', views.home),
    path('students-list/', views.student_list),
    path('student_details/<int:id>/', views.student_details),
    path('student_profile/<int:id>/<str:name>/',views.student_profile),

    re_path(r'^student/(?P<id>[0-9]+)/$',views.student_by_id),
    
    path('search-student/', views.search_student),
    # path('register/', views.register),

    
    path('registration-success/', views.registration_success, name='registration_success'),
    path('register/',views.register,name='register'),
    path('success/',views.registration_success,name='registration_success'),
]  