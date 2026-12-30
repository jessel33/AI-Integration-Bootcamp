# Views.py
#
#
from django.contrib import messages
from django.http import Http404
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .forms import ContactForm, LeadInquiryForm
from .repositories import (
    create_contact,
    create_lead_inquiry,
    get_all_lead_inquiries,
    get_lead_analyses_by_inquiry_id,
    get_lead_inquiry_by_id,
)
from .services import qualify_lead


# Create your views here.
def main(request):
    inquiries = get_all_lead_inquiries()

    return render(request, "main.html", {
            "inquiries": inquiries,
        })    
    

def create_contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            create_contact(form.cleaned_data)
            return redirect("create_lead_inquiry")
    else:
        form = ContactForm()
        
    return render(request, "create_contact.html", {"form": form})


def create_lead_inquiry_view(request):
    if request.method == "POST":
        form = LeadInquiryForm(request.POST)
        if form.is_valid():
            lead_inquiry_detail = create_lead_inquiry(form.cleaned_data)
            return redirect("lead_inquiry_details", inquiry_id=lead_inquiry_detail.inquiry_id)
    else:
        form = LeadInquiryForm()
        
    return render(request, "create_lead_inquiry.html", {"form": form})
    
def lead_inquiry_detail_view(request, inquiry_id):
    inquiry = get_lead_inquiry_by_id(inquiry_id)
    if inquiry is None:
        raise Http404("Inquiry not found")

    analyses = get_lead_analyses_by_inquiry_id(inquiry_id)

    return render(request, "lead_inquiry_details.html", {
        "inquiry": inquiry,
        "analyses": analyses,
    })    

@require_POST
def analyze_lead_view(request, inquiry_id):
    inquiry = get_lead_inquiry_by_id(inquiry_id)
    if inquiry is None:
            raise Http404("Inquiry not found")
        
    qualified_lead = qualify_lead(inquiry_id)
    if qualified_lead is None:
        messages.error(request, "Lead qualification did not proceed")

    return redirect("lead_inquiry_details", inquiry_id=inquiry_id)

