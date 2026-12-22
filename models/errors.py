from pydantic import BaseModel, Field


class ErrorDetail(BaseModel):
    type: str = Field(min_length=1)


class ErrorResponse(BaseModel):
    errors: list[ErrorDetail] = Field(min_length=1)
    request_id: str = Field(min_length=1)
