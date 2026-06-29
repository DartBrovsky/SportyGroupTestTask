from decimal import Decimal
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, PlainSerializer


def decimal_to_json_number(value: Decimal) -> float:
    return float(value)


Currency = Literal["EUR"]

MoneyAmount = Annotated[
    Decimal,
    Field(ge=Decimal("0.00"), max_digits=10, decimal_places=2),
    PlainSerializer(decimal_to_json_number, return_type=float, when_used="json"),
]
OddsAmount = Annotated[
    Decimal,
    Field(ge=Decimal("1.01"), le=Decimal("1000.00"), max_digits=6, decimal_places=2),
    PlainSerializer(decimal_to_json_number, return_type=float, when_used="json"),
]
StakeAmount = Annotated[
    Decimal,
    Field(ge=Decimal("1.00"), le=Decimal("100.00"), max_digits=5, decimal_places=2),
    PlainSerializer(decimal_to_json_number, return_type=float, when_used="json"),
]


class BaseAPIModel(BaseModel):
    """Base API model with strict contract parsing and alias support."""

    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
        str_strip_whitespace=True,
    )
