from django.urls import path
from .views import application_list,application_detail,add_application,edit_application,delete_application,signup,login_view,logout_view,dashboard
from .import views 
urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/',dashboard,name='dashboard'),
    path('logout/', logout_view, name='logout'),
    path('login/',login_view,name='login'),
    path('signup/',signup,name='signup'),
    path('delete_application/<int:id>/',delete_application,name='delete_application'),
    path('applications/', application_list, name='application_list'),
    path('application/<int:id>/',application_detail,name='application_detail'),
    path('add_application/', add_application, name='add_application'),
    path('edit_application/<int:id>/',edit_application,name='edit_application'),
]