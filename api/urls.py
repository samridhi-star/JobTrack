
from django.urls import path

from rest_framework.authtoken.views import obtain_auth_token

from .views import (
    application_list_api,
    application_detail_api,
    user_profile_api,
    change_password_api,
    resume_api,
    application_status_history_api,
    analytics_api,
)


urlpatterns = [
    path(
        'login/',
        obtain_auth_token,
        name='api_login'
    ),

    path(
        '',
        application_list_api,
        name='application_list_api'
    ),

    path(
        '<int:pk>/',
        application_detail_api,
        name='application_detail_api'
    ),

    path(
        'profile/',
        user_profile_api,
        name='user_profile_api'
    ),

    path(
        'change-password/',
        change_password_api,
        name='change_password_api'
    ),

    path(
        'resume/',
        resume_api,
        name='resume_api'
    ),

    path(
        '<int:pk>/history/',
        application_status_history_api,
        name='application-history'
    ),

    path(
        'analytics/',
        analytics_api,
        name='analytics'
    ),
]
