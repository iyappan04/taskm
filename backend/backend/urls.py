from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from main import views


from main.views_mod import assigned as assignedViews
from main.views_mod import received as receivedViews



urlpatterns = [
    
    # common
    path('admin/', admin.site.urls),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'), 
    path('', views.Home.as_view()),
    path('login/', views.MyTokenObtainPairView.as_view()),
    path('register/', views.registerUser, name="register"), 

    
    # my tasks
    path('overall_status/', views.getCountofTasks, name="getStatus"),
    path('get_my_tasks/', views.getMyTasks, name="getMyTasks"),
    path('create/task/', views.createTask),
    path('task/<int:pk>/', views.get_task),
    path('update/task/<int:pk>/', views.patch_task),
    path('delete/task/<int:pk>/', views.delete_task),


    # assigned
    path('assigned/overall_status/', assignedViews.getCountofTasks),
    path('assigned/get_my_tasks/', assignedViews.getMyTasks),
    path('assigned/create/task/', assignedViews.createTask),
    path('assigned/task/<int:pk>/', assignedViews.get_task),
    path('assigned/update/task/<int:pk>/', assignedViews.patch_task),
    path('assigned/delete/task/<int:pk>/', assignedViews.delete_task),
    
    # getUsersList
    path('users/', assignedViews.getUsersList),
    
    
    # received
    path('received/overall_status/', receivedViews.getCountofTasks),
    path('received/get_my_tasks/', receivedViews.getMyTasks),
    # path('received/create/task/', receivedViews.createTask),
    path('received/task/<int:pk>/', receivedViews.get_task),
    path('received/update/task/<int:pk>/', receivedViews.patch_task),
    # path('received/delete/task/<int:pk>/', assignedViews.delete_task),
    
    # admin
    path('admin_view/overall_status/', views.getadminCountofTasks),
    
]
