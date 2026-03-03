
from pydantic import BaseModel, Field
from typing import Annotated,Literal
from uuid import UUID


class Product(BaseModel):
    id: UUID
    sku: Annotated[str, Field(
        min_length=6,
        max_length=30, 
        title="SKU",
        description="Stock Keeping Unit",
        examples=["4152-4278-954", "adasd-frwf-gdbfgb"]),
    ]
    name: Annotated[
        str,
        Field(
            min_length=3,
            max_length=80,
            title="Product Name",
            description="Readable product name(3-80 charas)",
            examples=["Xiaomi Model Pro", "Apple Model X"],
        ),
    ]

    description: Annotated[
        str,
        Field(max_length=200, description="Short Product Description"),
    ]

    category:Annotated[
        str,
        Field(
            min_length=3,
            max_length=30,
            description="category Like mobiles/laptops/electronics/accessories",
            examples=["mobiles", "laptop"],
        ),
    ]

    brand: Annotated[
        str,
        Field(min_length=2, max_length=40, example=["Xiaomi", "Apple"]),
    ]

    price: Annotated[float, Field(gt=0, strict=True, description="Base Price (INR)")]
    currency: Literal["INR"]="INR"

    discount_precent: Annotated[
        int, 
        Field(ge=0,le=90, description="Discount in percent (0-90)"),
    ]=0

    stock: Annotated[int , Field(ge=0, description="Available stock (>=0)")]
    is_active: Annotated[bool, Field(description="is Product active")]


    rating: Annotated[
        float,
        Field(ge=0, le=5, strict=True, description="Rating out of five"),
    ]

