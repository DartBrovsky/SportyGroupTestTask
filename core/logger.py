import json
import logging
import os
import sys
from collections.abc import Mapping
from typing import Any

SENSITIVE_KEYS = {"authorization", "x-user-id", "token", "api-key", "password", "secret"}


def configure_logging(level: str | None = None) -> None:
    """Configure framework-wide console logging once."""

    selected_level = level or os.getenv("SPORTY_LOG_LEVEL", "INFO")
    root_logger = logging.getLogger()

    if root_logger.handlers:
        root_logger.setLevel(selected_level)
        return

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(
        logging.Formatter(
            fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
    )

    root_logger.addHandler(handler)
    root_logger.setLevel(selected_level)


def get_logger(name: str) -> logging.Logger:
    configure_logging()
    return logging.getLogger(name)


def mask_sensitive_data(data: Any) -> Any:
    """Return a copy of mapping/list data with sensitive values masked for logs."""

    if isinstance(data, Mapping):
        return {
            key: "***" if str(key).lower() in SENSITIVE_KEYS else mask_sensitive_data(value)
            for key, value in data.items()
        }

    if isinstance(data, list):
        return [mask_sensitive_data(item) for item in data]

    return data


def format_log_payload(payload: Any) -> str:
    masked_payload = mask_sensitive_data(payload)
    try:
        return json.dumps(masked_payload, ensure_ascii=False, sort_keys=True)
    except TypeError:
        return str(masked_payload)
