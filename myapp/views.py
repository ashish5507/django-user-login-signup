from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Feature
from django.contrib.auth.models import User,auth
from django.contrib import messages
# Create your views here.
def index(request):
    feature1 = Feature()
    feature1.id = 1
    feature1.name = 'Quick'
    feature1.description = 'out service is very quick'

    feature2 = Feature()
    feature2.id = 2
    feature2.name = 'Reliable'
    feature2.description = 'out service is very reliable'

    feature3 = Feature()
    feature3.id = 3
    feature3.name = 'secure'
    feature3.description = 'out service is very secure'

    feature4 = Feature()
    feature4.id = 4
    feature4.name = 'affordable'
    feature4.description = 'out service is very affordable'

    features = [feature1,feature2,feature3,feature4]


    return render(request,'index.html',{'features':features})


def register(request):
    if(request.method == 'POST'):
        pass1 = request.POST['pass1']
        pass2 = request.POST['pass2']
        username = request.POST['username']
        useremail = request.POST['useremail']

        if(pass1 == pass2):
            if(User.objects.filter(username = username).exists()):
                messages.info(request,"user already exists!")
                return redirect('register')
            
            elif(User.objects.filter(email = useremail).exists()):
                messages.info(request,"user email already exists!")
                return redirect('register')
            
            else:
                User.objects.create_user(username=username, email=useremail, password=pass1)
                User.save()
                return redirect('login')
        else:
            messages.info(request,"passwords do not match!")
            return redirect('register')
    else:
        return render(request,'register.html')
    
def login(request):
    if(request.method == 'POST'):
        username = request.POST['username']
        password = request.POST['userpass']

        user = auth.authenticate(username=username,password=password)

        if(user is not None):
            return redirect('/')
        else:
            messages.info(request,"invalid credentials!")
            return redirect('login')
    else:
        return render(request,'login.html')
    
def logout(request):
    auth.logout(request)
    return redirect('/')