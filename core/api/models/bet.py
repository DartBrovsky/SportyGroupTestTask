from enum import StrEnum

from pydantic import Field

from core.api.models.common import BaseAPIModel, Currency, MoneyAmount, OddsAmount, StakeAmount


class Selection(StrEnum):
    HOME = "HOME"
    DRAW = "DRAW"
    AWAY = "AWAY"


class PlaceBetRequest(BaseAPIModel):
    match_id: str = Field(alias="matchId", min_length=1)
    selection: Selection
    stake: StakeAmount


class PlaceBetResponse(BaseAPIModel):
    message: str = Field(min_length=1)
    match_id: str = Field(alias="matchId", min_length=1)
    selection: Selection
    stake: StakeAmount
    odds: OddsAmount
    payout: MoneyAmount
    balance: MoneyAmount
    currency: Currency = Field(default="EUR")
