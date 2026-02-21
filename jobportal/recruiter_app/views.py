from django.shortcuts import render,redirect
from django.http import HttpResponse
from recruiter_app.models import Recruiter,RecruiterDetails


def recruiter_signup(request):
    if request.method=="POST":
        username=request.POST.get("username")
        name=request.POST.get("fullname")
        email=request.POST.get("email")
        phone=request.POST.get("phone")
        password=request.POST.get("password")
        
        Recruiter.objects.create(
            username=username,
            name=name,
            email=email,
            phone=phone,
            password=password
        )
        
        
        
        return redirect("recruiter_login")
    else:
        return render(request,"./recruiter_app/signup.html")
    
    
def recruiter_login(request):
    if request.method=="POST":
        username=request.POST.get("username")
        password=request.POST.get("password")
        
        user=Recruiter.objects.filter(username=username,password=password).first()
        
        if user:
            request.session["recruiter_id"]=user.id
            request.session["recruiter_username"]=user.username
            request.session["recruiter_name"]=user.name
            request.session["recruiter_email"]=user.email
            request.session["recruiter_phone"]=user.phone
            return redirect("recruiter_dashboard")
        else:
            return redirect("recruiter_login")
    else:
        return render(request,"./recruiter_app/login.html")
    
    
def recruiter_dashboard(request):
    if "recruiter_username" not in request.session:
        return redirect("recruiter_login")
    username=request.session.get("recruiter_name")
    return render(request,"./recruiter_app/dashboard.html",
    {"username":username})

    
def recruiter_profile(request):
    if "recruiter_username" not in request.session:
        return redirect("recruiter_login")
    
    userid=request.session.get("recruiter_id")
    name=request.session.get("recruiter_name")
    email=request.session.get("recruiter_email")
    
    user=RecruiterDetails.objects.filter(user_id=userid).first()
    
    if user:
        bio=user.bio
        address=user.address
        profile_pic=user.profile_pic
    else:
        bio=None
        address=None
        profile_pic=None
    
    context={"name":name,"email":email,"bio":bio,"address":address,"profile_pic":profile_pic}
    return render(request,"./recruiter_app/profile.html",context)

def recruiter_profile_update(request):
    if "recruiter_username" not in request.session:
        return redirect("recruiter_login")
    if request.method =="POST":
        bio = request.POST.get("bio")
        address=request.POST.get("address")
        city=request.POST.get("city")
        state=request.POST.get("state")
        image=request.FILES.get("image")
        
        id=request.session.get("recruiter_id")
        recruiter_id=Recruiter.objects.filter(id = id).first()
        
        RecruiterDetails.objects.update_or_create(
            user=recruiter_id,
            defaults={
                "bio":bio,
                "address":address,
                "city":city,
                "state":state,
                "profile_pic":image
            }
        )
        return redirect("recruiter_profile")
    else:
        return render(request,"./recruiter_app/profile_update.html")







def recruiter_logout(request):
    request.session.flush()
    return redirect("recruiter_login")
    





# Create your views here.
