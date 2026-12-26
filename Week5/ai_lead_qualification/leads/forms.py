# forms.py
#
#

from django import forms

from .models import Contact, LeadInquiry


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = (
            "name",
            "company_name",
            "email",
            "phone",
            "preferred_contact_method"
            )


class LeadInquiryForm(forms.ModelForm):
    class Meta:
        model = LeadInquiry
        fields = (
            "contact",
            "service_interest",
            "request_description",
            "estimated_budget",
            "implementation_timeframe" 
        )
