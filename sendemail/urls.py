from django.urls import path
from django.shortcuts import redirect

from .views import SuccessView, ContactView

def redirect_to_contact(request):
    return redirect('contact')

urlpatterns = [
    path("", redirect_to_contact, name="home"),
    path("contact/", ContactView.as_view(), name="contact"),
    path("success/", SuccessView.as_view(), name="success"),
]