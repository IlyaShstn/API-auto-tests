from __future__ import annotations

from pydantic import BaseModel, Field


class DictionaryItem(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)


class Area(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    parent_id: str | None = None
    areas: list[Area] = Field(default_factory=list)
