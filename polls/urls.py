from django.urls import path 
from . import views

app_name = 'polls'

urlpatterns = [
    path('', views.IndexClassViews.as_view(), name='index'),
    path('<int:pk>/', views.PollsDetail.as_view(), name='detail'),
    path('item/', views.item, name='item'),
    #add item
    path('add/',views.CreateItem.as_view(),name='create_item'),
    #edit
    path('update/<int:id>/', views.update_item,name='update_item'),
    #delete
    path('delete/<int:id>/',views.delete_item,name='delete_item'),
]