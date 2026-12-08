from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path
from workspace import views
urlpatterns = [path('',views.home,name='home'),path('login/',auth_views.LoginView.as_view(),name='login'),path('logout/',auth_views.LogoutView.as_view(),name='logout'),path('api/workspace/',views.workspace_api,name='workspace_api'),path('admin/',admin.site.urls)]
