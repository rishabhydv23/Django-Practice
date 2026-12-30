from . import views
from django.urls import path

urlpatterns = [
    path('lost-item/',views.lost_item,name='lost-item'),
    path('find-item/<int:item_id>/',views.find_item,name='find-item'),
]
