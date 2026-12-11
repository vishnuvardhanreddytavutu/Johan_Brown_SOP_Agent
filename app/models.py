
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict


class Evidence(BaseModel):
    """Evidence supporting an SOP statement."""

    model_config = ConfigDict(extra="forbid")

    source_id: str = Field(min_length=1)
    source_title: str = Field(min_length=1)
    page_or_section: str = Field(min_length=1)
    supporting_text: str = Field(min_length=10)


class ChapterResult(BaseModel):
    """Validated output for one SOP chapter."""

    model_config = ConfigDict(extra="forbid")

    chapter_id: str = Field(pattern=r"^CH-\d{2}$")
    title: str = Field(min_length=5)
    status: Literal["accepted", "rejected", "needs_review"]
    content: str = Field(min_length=20)
    evidence: list[Evidence] = Field(default_factory=list)
    validation_notes: list[str] = Field(default_factory=list)
