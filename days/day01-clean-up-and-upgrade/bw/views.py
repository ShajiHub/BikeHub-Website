from django.shortcuts import redirect, render

from .forms import contactForm, loginForm, signupForm, sitedataForm
from .models import ContactModel, siteDataModel, User

# Day 1 clean-up:
# * removed imports we never used (urllib, HttpResponse, matplotlib,
#   serializers, json). matplotlib was not even installed on most computers.
# * removed the first of two "logout" functions (the second one replaced it anyway)
# * every view now ALWAYS returns a page. Before, a form with a mistake
#   returned nothing and Django showed an error screen.


def home(request):
    return render(request, "pages/home.html")


def about(request):
    return render(request, "pages/about.html")


def contact(request):
    if request.method == "POST":
        cform = contactForm(request.POST)
        if cform.is_valid():
            ContactModel.objects.create(
                db_user_first_name=cform.cleaned_data["userfname"],
                db_user_last_name=cform.cleaned_data["userlname"],
                db_user_email=cform.cleaned_data["useremail"],
                db_user_sub=cform.cleaned_data["usersub"],
                db_user_msg=cform.cleaned_data["usermsg"],
            )
            return render(request, "pages/contact.html", {"contactForm": contactForm(), "Message": "Message saved"})
    else:
        cform = contactForm()
    return render(request, "pages/contact.html", {"contactForm": cform})


def gallery(request):
    return render(request, "pages/gallery.html")


def login(request):
    error = request.session.pop("error", "")
    if request.method == "POST":
        form = loginForm(request.POST)
        if form.is_valid():
            user_email = form.cleaned_data["useremail"]
            user_pwd = form.cleaned_data["userpassword"]
            member = User.objects.filter(db_email=user_email, db_password=user_pwd).first()
            if member and user_email != "admin@gmail.com":
                request.session["ufirstname"] = member.db_first_name
                request.session["ulastname"] = member.db_last_name
                request.session["uemail"] = member.db_email
                return redirect("profile")
            elif user_email == "admin@gmail.com":
                # Warning: this lets ANYONE who types this email open sitedata.
                # We remove it on Day 3, when the Django admin takes over.
                return redirect("sitedata")
            error = "Please check the login information!!!"
    else:
        form = loginForm()
    return render(request, "pages/login.html", {"loginForm": form, "Error": error})


def shop(request):
    return render(request, "pages/shop.html")


def signup(request):
    error = ""
    if request.method == "POST":
        form = signupForm(request.POST)
        if form.is_valid():
            first = form.cleaned_data["fname"]
            last = form.cleaned_data["lname"]
            email = form.cleaned_data["email"]
            if User.objects.filter(db_email=email).exists():
                error = "User already exists!"
            else:
                # Still saves the password as plain text. We fix this on Day 6.
                User.objects.create(db_first_name=first, db_last_name=last,
                                    db_email=email, db_password=form.cleaned_data["password"])
                request.session["ufirstname"] = first
                request.session["ulastname"] = last
                request.session["uemail"] = email
                return redirect("profile")
    else:
        form = signupForm()
    return render(request, "pages/signup.html", {"signupForm": form, "Error": error})


def logout(request):
    for key in ["ufirstname", "ulastname", "uemail", "error"]:
        request.session.pop(key, None)
    return redirect("login")


def profile(request):
    if "uemail" in request.session:
        name = request.session["ufirstname"] + " " + request.session["ulastname"]
        return render(request, "pages/profile.html", {"Name": name, "Email": request.session["uemail"]})
    request.session["error"] = "Login to access profile!!!"
    return redirect("login")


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
    message = ""
    if request.method == "POST":
        # Day 1 fix: uploaded files arrive in request.FILES, not request.POST.
        # Without it the image was always "missing" and nothing was saved.
        form = sitedataForm(request.POST, request.FILES)
        if form.is_valid():
            siteDataModel.objects.create(
                db_bikeimage=form.cleaned_data["bikeimage"],
                db_biketitle=form.cleaned_data["biketitle"],
                db_bikeprice=form.cleaned_data["bikeprice"],
                db_bikeinfo=form.cleaned_data["bikeinfo"],
                db_bikecategory=form.cleaned_data["bikecategory"],
            )
            message = "Your data saved in DataBase!"
            form = sitedataForm()
    else:
        form = sitedataForm()
    return render(request, "pages/sitedata.html", {"sitedataForm": form, "Message": message})
