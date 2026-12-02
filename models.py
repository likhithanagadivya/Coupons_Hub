
from pydantic import BaseModel, Field
from datetime import date


class Coupon(BaseModel):

    title: str = Field(min_length=2, max_length=150)

    store_name: str = Field(min_length=2)

    category: str

    coupon_code: str = Field(min_length=2)

    discount: str

    description: str

    store_url: str

    expiry_date: date

    is_verified: int = Field(ge=0, le=1)
