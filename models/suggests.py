from pydantic import BaseModel, Field


class SuggestItem(BaseModel):
    id: str = Field(min_length=1)
    text: str = Field(min_length=1)


class SuggestResponse(BaseModel):
    items: list[SuggestItem]
