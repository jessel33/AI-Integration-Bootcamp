from django.urls import path

from . import views

urlpatterns = [
    path("main/", views.main, name="main"),
    path("create_contact/", views.create_contact_view,name="create_contact"),
    path("lead_inquiry/", views.create_lead_inquiry_view, name="lead_inquiry"),
    ]
