from django.urls import path
from . import views

urlpatterns = [
    path('set-cookie/', views.set_cookie, name='set-cookie'),
    path('get-cookie/', views.get_cookie, name='get-cookie'),
    path('delete-cookie/', views.delete_cookie, name='delete-cookie'),
    path('create-session/', views.create_session, name='create-session'),
    path('get-session/', views.get_session),
    path('update-session/',views.update_session),
    path('user/', views.users),
    path('search-user/', views.search_user),
    # path('login/', views.user_login, name='login'),
    # path('dashboard/', views.dashboard, name='dashboard'),


    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.user_logout, name='logout'),

]
