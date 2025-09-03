"""Exam URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from Question import views
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.SigninPage,name="signin"),
    path('login/',views.login_view,name="login"),
    path('exam/',views.index,name='exam'),
    path('quiz1/',views.quiz1_view, name='quiz1'),
    path('quiz2/',views.quiz2_view,name='quiz2'),
    path('quiz3/',views.quiz3_view,name='quiz3'),
    path('quiz4/',views.quiz4_view,name='quiz4'),
    path('quiz5/',views.quiz5_view,name='quiz5'),
    path('submittedquiz/',views.submitted,name='submittedquiz'),
    path('already_submitted/',views.onetime,name='already_submitted'),
    path('save-all-answers/', views.save_all_answers, name='save_all_answers'),
    path('save-answer/', views.save_single_answer, name='save_single_answer'),

    
    path('reset_password/',auth_views.PasswordResetView.as_view(template_name="password_reset.html"),name="reset_password"),
    path('reset_password_sent/',auth_views.PasswordResetDoneView.as_view(template_name="password_reset_sent.html"),name="password_reset_done"),
    path('reset/<uidb64>/<token>/',auth_views.PasswordResetConfirmView.as_view(template_name="password_reset_form.html"),name="password_reset_confirm"),
    path('reset_password_complete/',auth_views.PasswordResetCompleteView.as_view(template_name="password_reset_done.html"),name="password_reset_complete"),
  
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
