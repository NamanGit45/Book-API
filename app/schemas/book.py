from pydantic import BaseModel, ConfigDict, Field, field_validator
from decimal import Decimal

class BookCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(min_length=1, max_length=200)
    author: str = Field(min_length=1, max_length=100)
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)

class BookUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    title: str = Field(default=None, min_length=1, max_length=200)
    author: str  = Field(default=None, min_length=1, max_length=100)
    price: Decimal  = Field(default=None, gt=0, max_digits=10, decimal_places=2)

    @field_validator("title", "author", "price")
    @classmethod
    def not_null(cls, value):
        if value is None:
            raise ValueError("cannot be null")
        return value


class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    price: Decimal
    owner_id: int
    model_config = ConfigDict(from_attributes=True)
