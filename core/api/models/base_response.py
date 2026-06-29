from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class BaseAbstractResponse(BaseModel):
    """Framework-level response wrapper independent from requests.Response."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    status_code: int
    url: str
    method: str
    headers: dict[str, str] = Field(default_factory=dict)
    body: Any | None = None
    text: str = ""
    elapsed_ms: float = 0.0

    @property
    def is_success(self) -> bool:
        return 200 <= self.status_code < 300
