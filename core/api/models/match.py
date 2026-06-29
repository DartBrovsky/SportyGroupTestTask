from datetime import date

from pydantic import Field, RootModel

from core.api.models.common import BaseAPIModel, OddsAmount


class MatchOdds(BaseAPIModel):
    home: OddsAmount
    draw: OddsAmount
    away: OddsAmount


class Match(BaseAPIModel):
    id: str = Field(min_length=1)
    competition: str = Field(min_length=1)
    kickoff_date: date = Field(alias="kickoffDate")
    home_team: str = Field(alias="homeTeam", min_length=1)
    away_team: str = Field(alias="awayTeam", min_length=1)
    odds: MatchOdds


class MatchesResponse(RootModel[list[Match]]):
    root: list[Match]

    def __iter__(self):
        return iter(self.root)

    def __len__(self) -> int:
        return len(self.root)

    def __getitem__(self, index: int) -> Match:
        return self.root[index]
