from typing import List, Dict, Optional
from pydantic import BaseModel, Field


class Candidate(BaseModel):

    # ----------------------------
    # Basic Information
    # ----------------------------

    candidate_id: Optional[str] = None

    full_name: Optional[str] = None

    headline: Optional[str] = None

    current_company: Optional[str] = None

    years_experience: Optional[float] = None

    # ----------------------------
    # Contact
    # ----------------------------

    emails: List[str] = Field(default_factory=list)

    phones: List[str] = Field(default_factory=list)

    links: List[str] = Field(default_factory=list)

    # ----------------------------
    # Skills
    # ----------------------------

    skills: List[str] = Field(default_factory=list)

    # ----------------------------
    # Career
    # ----------------------------

    experience: List[Dict] = Field(default_factory=list)

    education: List[Dict] = Field(default_factory=list)

    # ----------------------------
    # Metadata
    # ----------------------------

    provenance: Dict[str, str] = Field(default_factory=dict)

    confidence: Dict[str, float] = Field(default_factory=dict)