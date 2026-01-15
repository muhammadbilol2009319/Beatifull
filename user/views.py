from django.shortcuts import render
from .forms import UserForm
from django.contrib.auth import logout
from django.shortcuts import render, redirect
from django.views import View
from django.http import HttpResponse
from user.models import Profile
# Create your views here.
def signup(request):
    form = UserForm()
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        else:
            return HttpResponse('malumot notogri')
    return render(request,'user/signup.html', context={'f':form})
class LogoutConfirmView(View):
    def get(self, request):
        return render(request, 'user/logout.html')

    def post(self, request):
        logout(request)
        return redirect('index')

def profile(request):
    title = 'User Profile'
    user = request.user
    try:
        profile = Profile.objects.get(user=user)
    except:
        profile = Profile.objects.create(user=user)
    malumotlar={
        'user':user,
        'profile':profile,
        'title':title

    }
    return render(request, 'user/profile.html', context=malumotlar)