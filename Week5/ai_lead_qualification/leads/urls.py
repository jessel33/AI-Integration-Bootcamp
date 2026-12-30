from django.urls import path

from . import views

urlpatterns = [
    path("main/", views.main, name="main"),
    path("contacts/new/", views.create_contact_view,name="create_contact"),
    path("inquiries/new/", views.create_lead_inquiry_view, name="create_lead_inquiry"),
    path("inquiries/<int:inquiry_id>/", views.lead_inquiry_detail_view, name="lead_inquiry_details"),
    path("inquiries/<int:inquiry_id>/analyze/", views.analyze_lead_view, name="analyze_lead")
    ]
