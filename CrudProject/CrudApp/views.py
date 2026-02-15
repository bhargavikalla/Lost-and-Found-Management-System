from django.shortcuts import render,redirect
from django.http import HttpResponse
from CrudApp.models import Item,Profile
from CrudApp.forms import ItemForm
from django.db.models import Q
from CrudApp.forms import RegistrationForm,ProfileForm
from django.contrib.auth import authenticate,login
from CrudProject import settings
from django.core.mail import send_mail



# Create your views here.

#add operation

def add(request):
    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('read')  # or another page after saving
    else:
        form = ItemForm()
    return render(request, 'add.html', {'form': form})


#read opearation

def read(request):
    status_filter = request.GET.get('status')     # For Lost/Found filter
    search_query = request.GET.get('query')       # For search bar

    items = Item.objects.all()

    if status_filter in ["Lost", "Found"]:
        items = items.filter(status=status_filter)

    if search_query:
        items = items.filter(
            Q(title__icontains=search_query) |
            Q(location__icontains=search_query)#Q used for complex operations like the or and and gates
        )

    return render(request, 'read.html', {
        'items': items,
        'selected': status_filter,
        'query': search_query
    })




#update operation

def update(request,id):
    a=Item.objects.get(id=id)
    if request.method=="POST":
        u=ItemForm(request.POST,instance=a)
        if u.is_valid():
            u.save()
            return redirect('/read')
    u=ItemForm(instance=a)
    return render(request,"update.html",{'u':u})
        

#Delete operation

def delete(request,id):
    u=Item.objects.get(id=id)
    if request.method=='POST':
        u.delete()
        return redirect('/read')
    return render(request,'delete.html',{'u':u})


#Register
def register(request):
    form=RegistrationForm()
    if request.method=="POST":
        form=RegistrationForm(request.POST)
        if form.is_valid:
            form.save()
            return HttpResponse("User Details are submitted!!!!")

    return render(request,'register.html',{'form':form})




#signin
def signin(request):
    if request.method=="POST":
        username=request.POST['unname']
        password=request.POST['pwsd']
        u=authenticate(username=username,password=password)
        if u:
            return redirect('/home')

        else:
            return redirect('/signin')


        
    return render(request,'signin.html',{})



#Profile

def profile(request):
    form=ProfileForm()
    if request.method=="POST":
        form=ProfileForm(request.POST,request.FILES)#files used for storing the profile
        if form.is_valid():
            form.save()
            return HttpResponse("<h2>Image uploaded Successfully!!!1")
    return render(request,"profile.html",{'f':form})


#Data

def data(request):
    d=Profile.objects.all()
    
    return render(request,'data.html',{'data':d})




#Mail
def mail(request):
    if request.method=="POST":
        rcr=request.POST['sn']
        sbj=request.POST['sb']
        m=request.POST['msg']
        t=settings.EMAIL_HOST_USER
        res=send_mail(sbj,m,t,[rcr])
        if res==1:
            print("Mail sent")
        else:
            print("not send")
 
    return render(request,'mail.html',{})


#home file

def home(request):
    return render(request,'home.html',{})
    


 



