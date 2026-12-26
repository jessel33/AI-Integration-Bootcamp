# Views.py
#
#
from django.http import Http404, HttpResponse
from django.shortcuts import redirect, render
from django.template import loader

from .forms import ContactForm, LeadInquiryForm
from .repositories import (
    create_contact,
    create_lead_inquiry,
    get_lead_analyses_by_inquiry_id,
    get_lead_inquiry_by_id,
)


# Create your views here.
def main(request):
    template = loader.get_template("main.html")
    return HttpResponse(template.render())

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
            return redirect("lead_inquiry_detail", inquiry_id=lead_inquiry_detail.inquiry_id)
    else:
        form = LeadInquiryForm()
        
    return render(request, "lead_inquiry.html", {"form": form})
    
def lead_inquiry_detail_view(request, inquiry_id):
    inquiry = get_lead_inquiry_by_id(inquiry_id)
    if inquiry is None:
        raise Http404("Inquiry not found")

    analyses = get_lead_analyses_by_inquiry_id(inquiry_id)

    return render(request, "lead_inquiry_detail.html", {
        "inquiry": inquiry,
        "analyses": analyses,
    })    
    
    