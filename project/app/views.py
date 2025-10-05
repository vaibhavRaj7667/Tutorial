from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Tutorial,TutorialCategory,TutorialSeries
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout, authenticate
from .forms import LoginForm
from django.shortcuts import render, get_object_or_404

def homepage(request):
    return render(request=request,
                  template_name="content.html",
                  context ={"tutorial": TutorialCategory.objects.all()})

def single_slug(request, single_slug):
    categories = [category.category_slug for category in TutorialCategory.objects.all()]
    

    if single_slug in categories:
        matching_series = TutorialSeries.objects.filter(tutorial_category__category_slug=single_slug)
        series_urls = {}

        for m in matching_series.all():
            part_one = Tutorial.objects.filter(tutorial_series__tutorial_series= m.tutorial_series).earliest("tutorial_published")
            series_urls[m] = part_one.tutorial_slug

            # print(m)

    return render(request=request,
                  template_name="category.html",
                  context={"tutorial_series": matching_series, "part_ones":series_urls})

def course_content(request, id, tutorial_slug=None):
    series = get_object_or_404(TutorialSeries, pk=id)
    if tutorial_slug:
        data = get_object_or_404(Tutorial, tutorial_slug=tutorial_slug)
        all_data = Tutorial.objects.filter(tutorial_series=series).order_by("tutorial_published")
    else:
        data = Tutorial.objects.filter(tutorial_series=series).order_by("tutorial_published").first()
        all_data = Tutorial.objects.filter(tutorial_series=series).order_by("tutorial_published")
        

    context = {
        "tutorials": data,
        "all_data":all_data,
       
    }

    return render(request, "course_content.html", context)



def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user= form.save()
            login(request, user)
            return redirect("/app")
    else:
        form = UserCreationForm
        return render(request, template_name="register.html", context={"form":form})
    
def login_user(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect("/app")
            else:
                return HttpResponse("Invalid credentials")
    else:
        form = LoginForm()
    return render(request, template_name="login.html", context={"form": form})


def logout_user(request):
    logout(request)
    return redirect('homepage')