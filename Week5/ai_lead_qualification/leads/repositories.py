# Repositories.py
#
from django.db.models import OuterRef, Subquery

from .models import Contact, LeadAnalysis, LeadInquiry


def create_contact(contact_data):
    contact = Contact.objects.create(**contact_data)
    return contact

def create_lead_inquiry(inquiry_data):
    lead_inquiry = LeadInquiry.objects.create(**inquiry_data)
    return lead_inquiry

def get_lead_inquiry_by_id(inquiry_id):
    """This function takes an integer representing the Inquiry ID desired from the database, then it returns the lead inquiry model object if one exists or it will return None"""

    try:
        lead_inquiry = LeadInquiry.objects.get(pk=inquiry_id)
        return lead_inquiry
    except LeadInquiry.DoesNotExist:
        return None


def create_lead_analysis(analysis_data):
    """This function takes analysis data in the form of a dictionary. Creates a LeadAnalysis database record. Then returns the newly created model instance."""
    lead_analysis = LeadAnalysis.objects.create(**analysis_data)
    return lead_analysis

def get_lead_analyses_by_inquiry_id(inquiry_id):

    entries = LeadAnalysis.objects.filter(inquiry_id=inquiry_id).order_by("-analysis_date")
    return entries

def get_all_lead_inquiries():

    latest_analysis = LeadAnalysis.objects.filter(inquiry_id=OuterRef("pk")).order_by("-analysis_date").values("follow_up_recommendation")[:1]
    
    all_leads = (
        LeadInquiry.objects.annotate(latest_recommendation=Subquery(latest_analysis)).select_related("contact").order_by("-submission_date")

    )
    return all_leads
