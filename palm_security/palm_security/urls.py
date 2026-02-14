"""
URL configuration for palm_security project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from landing.views import *
from landing.views import update_worker




urlpatterns = [
    path('admin/', admin.site.urls),
    path('',palm_landing_page,name='palm_landing_page'),
    path('palm_register_page/',palm_register_page,name='palm_register_page'),
    path('palm_login_page/',palm_login_page,name='palm_login_page'),
    path('palm_dashboard_page/',palm_dashboard_page,name='palm_dashboard_page'),
    path('admin-login/', admin_login_view, name='admin_login'),
    path('superadmin-dashboard/', superadmin_dashboard_view, name='superadmin_dashboard'),
    path('admin_logout_view/', admin_logout_view, name='admin_logout_view'),
    path('logout_view/', logout_view, name='logout_view'),
    path('services/create/',service_create, name='admin_service_create'),
    path('services/edit/<int:service_id>/',service_edit, name='admin_service_edit'),
    path('clientmanagement/', clientmanagement, name='clientmanagement'),
    path('adminservicerequest/', adminservicerequest, name='adminservicerequest'),
    path('services/', service_grid, name='service_grid'),
    path('services/<int:service_id>/', service_details, name='service_detail'),
    path('register-worker/', register_worker, name='register_worker'),
    path('workers/', worker_list, name='worker_list'),
    path('staffmanagement/', staffmanagement, name='staffmanagement'),
    path('service_list/', service_list, name='service_list'),  # Service list page
    path('request-service/<int:service_id>/', request_service, name='request_service'),  # Request service page
    path('clientservicelogs/', clientservicelogs, name='clientservicelogs'),  # Service list page
    path('delete-user/<int:user_id>/',delete_user, name='delete_user'),
    path('edit-worker/<int:worker_id>/', edit_worker, name='edit_worker'),
    path('delete-worker/<int:worker_id>/', delete_worker, name='delete_worker'),
    path('service/edit/<int:service_id>/', edit_service, name='edit_service'),
    path('service/delete/<int:service_id>/', delete_service, name='delete_service'),
    path('servicedetail/', servicedetail, name='servicedetail'),
    path('ongoing_requests/', ongoing_requests, name='ongoing_requests'),
    path('approved-requests/', user_approved_requests, name='approved_requests'),
    path('completed-requests/', user_completed_requests, name='completed_requests'),
    path('update_worker/<int:worker_id>/', update_worker, name='update_worker'),


    

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
