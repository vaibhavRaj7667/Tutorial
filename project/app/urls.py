from .views import homepage, register,login_user,logout_user, single_slug, course_content
from django.urls import path


urlpatterns = [
    path('', homepage, name='homepage'),
    path('register', register, name="register"),
    path('login', login_user, name="login_user"),
    path('logout', logout_user, name="logout_user"),
    path('<single_slug>',single_slug, name="single_slug"),
    path('course/<int:id>/', course_content, name="course_content"),
    path('course/<int:id>/<slug:tutorial_slug>/', course_content, name="course_content"),
   
]