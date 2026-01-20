"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path, include
from users.views import (
    UserRegistrationView,
    MyTokenObtainPairView, # Use custom token obtain view
    UserStatusUpdateView, # Import UserStatusUpdateView
    UserReportListView, # Import UserReportListView
)
from offers.views import ( # Import OfferDataIngestionView
    OfferDataIngestionView,
)
from forms.views import ( # Import form views
    FormSubmissionListCreateView,
    FormSubmissionRetrieveUpdateDestroyView,
)
from post_joining.views import ( # Import post_joining views
    PostJoiningDetailsRetrieveUpdateView,
)
from rest_framework_simplejwt.views import (
    TokenRefreshView,
    TokenVerifyView,
)
from . import views # Import views from the current app (core)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'), # Homepage
    path('register/', views.register, name='register_page'), # Templated registration page
    path('login/', views.login_view, name='login_page'),     # Templated login page
    path('dashboard/', views.dashboard, name='dashboard'),   # Candidate Dashboard
    path('forms/manage/', views.form_management, name='form_management'), # Form Management Page
    path('post-joining/details/', views.post_joining_details_view, name='post_joining_details'), # Post-Joining Details Page
    path('hr/report/', views.hrss_rc_report_view, name='hrss_rc_report'), # HRSS/RC Report Page
    path('v1/register/', UserRegistrationView.as_view(), name='register'),
    path('v1/token/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'), # Use custom token obtain view
    path('v1/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('v1/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
    path('v1/users/<uuid:pk>/status/', UserStatusUpdateView.as_view(), name='user_status_update'),
    path('v1/offers/ingest/', OfferDataIngestionView.as_view(), name='offer_data_ingest'),
    path('v1/my-forms/', FormSubmissionListCreateView.as_view(), name='my_forms_list_create'),
    path('v1/my-forms/<uuid:pk>/', FormSubmissionRetrieveUpdateDestroyView.as_view(), name='my_forms_detail'),
    path('v1/hr/users-report/', UserReportListView.as_view(), name='hr_users_report'),
    path('v1/my-post-joining-details/', PostJoiningDetailsRetrieveUpdateView.as_view(), name='my_post_joining_details'),
]
