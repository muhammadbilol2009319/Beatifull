from django.urls import path
from .views import LogoutConfirmView
from django.contrib.auth.views import LoginView
from .views import signup, profile
urlpatterns = [
    path('login/', LoginView.as_view(template_name='user/login.html'), name='login'),
    path('logout/', LogoutConfirmView.as_view(), name='logout'),
    path('signup/', signup, name='signup'),
    path('profile', profile, name='profile')
]