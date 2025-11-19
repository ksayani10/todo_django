from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import TODO

def signup(request):
    if request.method == 'POST':
        fnm = request.POST.get('fnm')        # username
        emailid = request.POST.get('emailid')
        pwd = request.POST.get('pwd')

        # ✅ 1. Check if username already exists
        if User.objects.filter(username=fnm).exists():
            return render(request, 'signup.html', {
                'error': 'This username is already taken. Please choose another one.',
            })

        # ✅ 2. Optionally check if email already exists
        if User.objects.filter(email=emailid).exists():
            return render(request, 'signup.html', {
                'error': 'This email is already registered. Try logging in instead.',
            })

        # ✅ 3. Create the user
        User.objects.create_user(username=fnm, email=emailid, password=pwd)
        return redirect('/loginn')

    return render(request, 'signup.html')

     
        
        
        
        
    

def loginn(request):
    if request.method == 'POST':
        fnm=request.POST.get('fnm')
        pwd=request.POST.get('pwd')
        print(fnm,pwd)
        userr=authenticate(request,username=fnm,password=pwd)
        if userr is not None:
            login(request,userr)
            return redirect('/todopage')
        else:
            return redirect('/loginn')
               
    return render(request, 'loginn.html')
        
# @login_required(login_url='/loginn')
def todo(request):
    if request.method == 'POST':
        title=request.POST.get('title')
        print(title)
        obj=models.TODOO(title=title,user=request.user)
        obj.save()
        user=request.user        
        res=models.TODOO.objects.filter(user=user).order_by('-date')
        return redirect('/todopage',{'res':res})
        
    
    res=models.TODOO.objects.filter(user=request.user).order_by('-date')
    return render(request, 'todo.html',{'res':res,})

# def delete_todo(request,srno):
#     print(srno)
#     obj=models.TODOO.objects.get(srno=srno)
#     obj.delete()
#     return redirect('/todopage')

# @login_required(login_url='/loginn')
# def edit_todo(request, srno):
#     if request.method == 'POST':
#         title = request.POST.get('title')
#         print(title)
#         obj = models.TODOO.objects.get(srno=srno)
#         obj.title = title
#         obj.save()
#         return redirect('/todopage')

#     obj = models.TODOO.objects.get(srno=srno)
#     return render(request, 'edit_todo.html', {'obj': obj})





# def signout(request):
#     logout(request)
#     return redirect('/loginn')