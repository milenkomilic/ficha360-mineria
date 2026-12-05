"""Polite HTTP client for SNIFA: identifiable user-agent, throttling and a single allowed host."""

import time
from collections.abc import Callable
from typing import Any, Protocol
from urllib.parse import urlparse

import requests

USER_AGENT = "ficha360-research/0.1 (personal research)"
ALLOWED_HOST = "snifa.sma.gob.cl"


class Response(Protocol):
    @property
    def status_code(self) -> int: ...

    @property
    def content(self) -> bytes: ...


def _default_request(method: str, url: str, **kwargs: Any) -> Response:
    return requests.request(method, url, **kwargs)


class PoliteClient:
    def __init__(
        self,
        request: Callable[..., Response] = _default_request,
        sleep: Callable[[float], None] = time.sleep,
        now: Callable[[], float] = time.monotonic,
        min_interval: float = 3.0,
    ) -> None:
        self._request = request
        self._sleep = sleep
        self._now = now
        self._min_interval = min_interval
        self._last: float | None = None

    def _send(self, method: str, url: str, **kwargs: Any) -> Response:
        if urlparse(url).hostname != ALLOWED_HOST:
            raise ValueError(f"Host not allowed: {url}")
        if self._last is not None:
            wait = self._min_interval - (self._now() - self._last)
            if wait > 0:
                self._sleep(wait)
        response = self._request(method, url, headers={"User-Agent": USER_AGENT}, timeout=60, **kwargs)
        self._last = self._now()
        return response

    def get(self, url: str) -> Response:
        return self._send("GET", url)

    def post(self, url: str, data: dict[str, str]) -> Response:
        return self._send("POST", url, data=data)
