from collections.abc import Mapping
from typing import Any, Self
from urllib.parse import urljoin

import requests

from core.api.models.base_response import BaseAbstractResponse
from core.config import Settings
from core.logger import format_log_payload, get_logger, mask_sensitive_data


class AbstractAPIClient:
    """Base REST client with logging, auth headers, and common HTTP methods."""

    def __init__(
        self,
        settings: Settings,
        *,
        session: requests.Session | None = None,
        default_headers: Mapping[str, str] | None = None,
    ) -> None:
        self.settings = settings
        self.base_url = settings.base_url
        self.timeout_seconds = settings.timeout_seconds
        self.verify_ssl = settings.verify_ssl
        self.session = session or requests.Session()
        self.logger = get_logger(self.__class__.__name__)
        self.default_headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
            "x-user-id": settings.user_id,
        }

        if default_headers:
            self.default_headers.update(default_headers)

    def get(
        self,
        endpoint: str,
        *,
        params: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> BaseAbstractResponse:
        return self._request("GET", endpoint, params=params, headers=headers)

    def post(
        self,
        endpoint: str,
        *,
        json: Any | None = None,
        params: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> BaseAbstractResponse:
        return self._request("POST", endpoint, json_body=json, params=params, headers=headers)

    def put(
        self,
        endpoint: str,
        *,
        json: Any | None = None,
        params: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> BaseAbstractResponse:
        return self._request("PUT", endpoint, json_body=json, params=params, headers=headers)

    def patch(
        self,
        endpoint: str,
        *,
        json: Any | None = None,
        params: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> BaseAbstractResponse:
        return self._request("PATCH", endpoint, json_body=json, params=params, headers=headers)

    def delete(
        self,
        endpoint: str,
        *,
        params: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> BaseAbstractResponse:
        return self._request("DELETE", endpoint, params=params, headers=headers)

    def close(self) -> None:
        self.session.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()

    def _request(
        self,
        method: str,
        endpoint: str,
        *,
        json_body: Any | None = None,
        params: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> BaseAbstractResponse:
        url = self._build_url(endpoint)
        request_headers = self._merge_headers(headers)
        request_body = self._serialize_payload(json_body)

        self._log_request(method, url, params, request_headers, request_body)

        response = self.session.request(
            method=method,
            url=url,
            params=params,
            json=request_body,
            headers=request_headers,
            timeout=self.timeout_seconds,
            verify=self.verify_ssl,
        )
        wrapped_response: BaseAbstractResponse = self._build_response(method, response)

        self._log_response(wrapped_response)

        return wrapped_response

    def _build_url(self, endpoint: str) -> str:
        normalized_endpoint = endpoint.lstrip("/")
        return urljoin(f"{self.base_url}/", normalized_endpoint)

    def _merge_headers(self, headers: Mapping[str, str] | None = None) -> dict[str, str]:
        merged_headers = dict(self.default_headers)
        if headers:
            merged_headers.update(headers)
        return merged_headers

    def _serialize_payload(self, payload: Any | None) -> Any | None:
        if payload is None:
            return None

        if hasattr(payload, "model_dump"):
            return payload.model_dump(mode="json", by_alias=True, exclude_none=True)

        if isinstance(payload, Mapping):
            return dict(payload)

        return payload

    def _build_response(self, method: str, response: requests.Response) -> BaseAbstractResponse:
        response_body: Any | None
        try:
            response_body = response.json()
        except ValueError:
            response_body = None

        return BaseAbstractResponse(
            status_code=response.status_code,
            url=response.url,
            method=method,
            headers=dict(response.headers),
            body=response_body,
            text=response.text,
            elapsed_ms=response.elapsed.total_seconds() * 1000,
        )

    def _log_request(
        self,
        method: str,
        url: str,
        params: Mapping[str, Any] | None,
        headers: Mapping[str, str],
        body: Any | None,
    ) -> None:
        self.logger.info(
            "API request: %s",
            format_log_payload(
                {
                    "method": method,
                    "url": url,
                    "params": params,
                    "headers": mask_sensitive_data(headers),
                    "body": body,
                }
            ),
        )

    def _log_response(self, response: BaseAbstractResponse) -> None:
        log_method = self.logger.info if response.is_success else self.logger.warning
        log_method(
            "API response: %s",
            format_log_payload(
                {
                    "method": response.method,
                    "url": response.url,
                    "status_code": response.status_code,
                    "elapsed_ms": round(response.elapsed_ms, 2),
                    "body": response.body if response.body is not None else response.text,
                }
            ),
        )
