# Services.py
#
#

from .ai_client import analyze_lead
from .repositories import create_lead_analysis, get_lead_inquiry_by_id


def qualify_lead(inquiry_id):
    """Retrieve a lead inquiry and return the newly created model instance.  Return None if the inquiry does not exist or if the AI analysis fails.
    """

    lead_inquiry = get_lead_inquiry_by_id(inquiry_id)
    if lead_inquiry is None:
        return None


    relevant_lead_information = {
        "service_interest": lead_inquiry.service_interest,
        "request_description": lead_inquiry.request_description,
        "estimated_budget": lead_inquiry.estimated_budget,
        "implementation_timeframe": lead_inquiry.implementation_timeframe
    }

    analyzed_lead = analyze_lead(relevant_lead_information)
    if analyzed_lead is None:
        return None

    if not analyzed_lead.follow_up_recommendation.strip():
        return None

    if len(analyzed_lead.follow_up_recommendation) > 1000:
        return None 

    analyzed_lead_dict = analyzed_lead.model_dump()
    analyzed_lead_dict["inquiry"] = lead_inquiry

    created_analysis = create_lead_analysis(analyzed_lead_dict)
    return created_analysis

