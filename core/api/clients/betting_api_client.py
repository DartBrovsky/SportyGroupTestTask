from core.api.clients.abstract_api_client import AbstractAPIClient
from core.api.models.base_response import BaseAbstractResponse
from core.api.models.bet import PlaceBetRequest


class BettingAPIClient(AbstractAPIClient):
    """Endpoint-specific client for the single bet placement application."""

    def get_matches(self) -> BaseAbstractResponse:
        return self.get("/api/matches")

    def get_balance(self) -> BaseAbstractResponse:
        return self.get("/api/balance")

    def place_bet(self, request: PlaceBetRequest) -> BaseAbstractResponse:
        return self.post("/api/place-bet", json=request)

    def reset_balance(self) -> BaseAbstractResponse:
        return self.post("/api/reset-balance")
