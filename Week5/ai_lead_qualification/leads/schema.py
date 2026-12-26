# schemas.py
# This file will be used to define and eventualy validate
# the AI's output structure.
#

from typing import Literal

from pydantic import BaseModel


class LeadQualification(BaseModel):
    interest_level: Literal["Low", "Medium", "High", "Unknown"]
    urgency: Literal["Low", "Medium", "High", "Unknown"]
    service_fit: Literal["Poor", "Partial", "Strong", "Unknown"]
    follow_up_recommendation: str
