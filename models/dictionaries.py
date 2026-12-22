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


class IndustryItem(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    industries: list[DictionaryItem] = Field(default_factory=list)


class RoleCategory(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    roles: list[DictionaryItem] = Field(min_length=1)


class ProfessionalRolesResponse(BaseModel):
    categories: list[RoleCategory] = Field(min_length=1)


class MetroLine(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    stations: list[DictionaryItem] = Field(default_factory=list)


class MetroResponse(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    lines: list[MetroLine] = Field(min_length=1)

class CurrencyItem(BaseModel):
    code: str = Field(min_length=1)
    abbr: str = Field(min_length=1)
    name: str = Field(min_length=1)
