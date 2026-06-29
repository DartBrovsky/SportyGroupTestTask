from pydantic import Field

from core.api.models.common import BaseAPIModel, Currency, MoneyAmount


class BalanceResponse(BaseAPIModel):
    balance: MoneyAmount
    currency: Currency = Field(default="EUR")


class ResetBalanceResponse(BalanceResponse):
    message: str = Field(min_length=1)
