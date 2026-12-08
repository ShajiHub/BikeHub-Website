from urllib import response
from django.shortcuts import render, redirect
from django.http import HttpResponse
from matplotlib.style import use
from .forms import sitedataForm, signupForm, loginForm, contactForm
from .models import User, ContactModel, siteDataModel

from django.core import serializers
import json

def home(request):
    return render(request, 'pages/home.html')

def about(request):
    return render(request, "pages/about.html")

def contact(request):
   if request.method == 'POST':
       submitted_form = contactForm(request.POST)
       if submitted_form.is_valid():
          userFirstName = submitted_form.cleaned_data['userfname']
          userLastName = submitted_form.cleaned_data['userlname']
          userEmail = submitted_form.cleaned_data['useremail']
          userSub = submitted_form.cleaned_data['usersub']
          userMsg= submitted_form.cleaned_data['usermsg']
          contact_table = ContactModel(db_user_first_name = userFirstName, db_user_last_name = userLastName, db_user_email = userEmail, db_user_sub = userSub, db_user_msg = userMsg)
          contact_table .save()
          msg = "Message saved" 
          cform = contactForm() 
          return render(request, "pages/contact.html", {'contactForm' : cform, 'Message' : msg})
   else:       
       cform = contactForm() 
       return render(request, "pages/contact.html", {'contactForm' : cform})

def gallery(request):
    return render(request, "pages/gallery.html")

def login(request):
    if request.method == 'POST':
       submitted_form = loginForm(request.POST)
       if submitted_form.is_valid():
          userEmail = submitted_form.cleaned_data['useremail']
          userPwd = submitted_form.cleaned_data['userpassword']
          adminCheck = userEmail != 'admin@gmail.com'
          member = User.objects.filter(db_email = userEmail, db_password = userPwd)
          if member and adminCheck:
              member = serializers.serialize('json',member)   
              userinfo = json.loads(member)  
              request.session['ufirstname'] = userinfo[0]['fields']['db_first_name']
              request.session['ulastname'] = userinfo[0]['fields']['db_last_name']
              request.session['uemail'] = userinfo[0]['fields']['db_email']
              return redirect( 'profile')
          elif userEmail == 'admin@gmail.com':  
              return redirect( 'sitedata')
          else:
             error = "Please check the login information!!!" 
             form1 = loginForm() 
             return render(request, "pages/login.html", {'loginForm' : form1, 'Error': error})

    else:
        if request.session.has_key('error'):
            error = request.session['error']
        else:
             error = ""
        form = loginForm()
        return render(request, "pages/login.html", {'loginForm' : form, 'Error': error})

def shop(request):
    return render(request, "pages/shop.html")

def logout(request):
     return redirect('/login')

def signup(request):
    if request.method == 'POST':
           submitted_form = signupForm(request.POST)

           if submitted_form.is_valid():
              #getting user input and storing it in variables
              userFirstName = submitted_form.cleaned_data['fname']
              userLastName = submitted_form.cleaned_data['lname']
              userEmail = submitted_form.cleaned_data['email']
              userPwd = submitted_form.cleaned_data['password']
                  
              #passing/insert user input to database
              if User.objects.filter(db_email = userEmail): # select * from User where db_email=userEmail
                 error = "User already exists!" 
                 form = signupForm() 
                 return render(request, "pages/signup.html", {'signupForm' : form, 'Error': error})
              else:
                 user_data = User(db_first_name = userFirstName, db_last_name = userLastName, db_email = userEmail, db_password = userPwd)
                 user_data.save()
                  
                #storing user input in session variables
                 request.session['ufirstname'] = userFirstName
                 request.session['ulastname'] = userLastName
                 request.session['uemail'] = userEmail
                 return redirect( '/profile')
    else:
           form = signupForm() # create instance of class(signupForm) we created in forms.py
           return render(request, "pages/signup.html",{'signupForm' : form})# passing variable(form) and name of variable(signupForm)as well

def logout(request):
    if request.session.has_key('ulastname'):
     del request.session['ulastname']
    if request.session.has_key('ufirstname'):
     del request.session['ufirstname']
    if request.session.has_key('uemail'): 
     del request.session['uemail']
     if request.session.has_key('error'):
        del request.session['error']
     return redirect('/login')

def profile(request):
    if request.session.has_key('uemail'):
           #return render(request, "pages/profile.html",{'lastName':request.session['ulastname']})
           return render(request, "pages/profile.html",{'Name':request.session['ufirstname'] + " " + request.session['ulastname'],'Email':request.session['uemail']})
         #  return render(request, "pages/profile.html")
    else:
           request.session['error'] = "Login to access profile!!!"  
           return redirect('login') 

def cart(request):
    return render(request, "pages/cart.html")

def kidsbike(request):
    return render(request, "pages/kidsbike.html")

def womensbike(request):
    return render(request, "pages/womensbike.html")

def mensbike(request):
    return render(request, "pages/mensbike.html")

def sportsbike(request):
    return render(request, "pages/sportsbike.html")

def accessories(request):
    return render(request, "pages/accessories.html")

def sitedata(request):
  if request.method == 'POST':
       
        submitted_form = sitedataForm(request.POST)

        if submitted_form.is_valid():
              #getting bike info and storing it in variables
              BikeName = submitted_form.cleaned_data['bikeimage']
              BikeTitle = submitted_form.cleaned_data['biketitle']
              BikePrice = submitted_form.cleaned_data['bikeprice']
              BikeInfo = submitted_form.cleaned_data['bikeinfo']
              BikeCategory = submitted_form.cleaned_data['bikecategory']

              bike_data = siteDataModel(db_bikeimage = BikeName, db_biketitle = BikeTitle, db_bikeprice = BikePrice, db_bikeinfo = BikeInfo, db_bikecategory =BikeCategory)
              bike_data.save()
                  
             #storing admin input in session variables
            #   request.session['s_bikename'] = BikeName
            #   request.session['s_biketitle'] = BikeTitle
            #   request.session['s_bikeprice'] = BikePrice
            #   request.session['s_bikeInfo'] = BikeInfo
              msg = "Your data saved in DataBase!"
              form = sitedataForm()
              return render(request, "pages/sitedata.html",{'sitedataForm' : form,'Message' : msg})
  else:
     form = sitedataForm() 
     return render(request, "pages/sitedata.html",{'sitedataForm' : form})

# Create your views here.
