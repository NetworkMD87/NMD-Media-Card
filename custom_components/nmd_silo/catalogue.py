"""Minimal HTTPS client for the Silo profile and catalogue read endpoints."""

import asyncio
import json
import re
from urllib.parse import quote, urlsplit

from aiohttp import ClientError, ClientTimeout


PROFILE_ID = re.compile(r"[A-Za-z0-9_-]{1,128}")
_MAX_RESPONSE_BYTES = 1024 * 1024


def server_origin(value):
    """Return a verified HTTPS origin with no path or credentials."""
    try:
        origin = urlsplit(value)
        origin.port  # Detect invalid explicit ports.
    except ValueError:
        origin = None
    if (
        not origin or origin.scheme != "https" or not origin.hostname
        or origin.username is not None or origin.password is not None
        or origin.path not in ("", "/") or origin.query or origin.fragment
        or any(character.isspace() or ord(character) < 32 or character in "\\?#\x7f" for character in value)
    ):
        raise ValueError("Expected the HTTPS origin of the Silo server")
    return value.rstrip("/")


class LookupUnavailable(Exception):
    """The Silo server may be reachable again later."""


class LookupRejected(Exception):
    """The configured account, server address or profile needs attention."""


class Catalogue:
    """Only read metadata from the configured Silo origin."""

    def __init__(self, session, origin, api_key):
        self._session = session
        self._origin = server_origin(origin)
        self._api_key = api_key
        self._requests = asyncio.Semaphore(4)

    async def _get(self, path, profile_id=None):
        headers = {"Accept": "application/json", "Authorization": f"Bearer {self._api_key}"}
        if profile_id is not None:
            headers["X-Profile-Id"] = profile_id
        try:
            async with asyncio.timeout(10), self._requests, self._session.get(
                self._origin + path, headers=headers, allow_redirects=False,
                timeout=ClientTimeout(total=8), raise_for_status=False,
            ) as response:
                if response.status == 429 or response.status >= 500:
                    raise LookupUnavailable
                if response.status in (401, 403) or 300 <= response.status < 400:
                    raise LookupRejected
                if response.status != 200:
                    return None
                body = bytearray()
                async for chunk in response.content.iter_chunked(16384):
                    body.extend(chunk)
                    if len(body) > _MAX_RESPONSE_BYTES:
                        return None
                data = json.loads(body)
                return data if isinstance(data, dict) else None
        except (ClientError, TimeoutError):
            raise LookupUnavailable from None
        except (ValueError, RecursionError):
            return None

    async def profiles(self):
        """Read the profiles available to this key for selection in setup."""
        profiles = (await self._get("/api/v2/profiles") or {}).get("items")
        if not isinstance(profiles, list):
            raise LookupRejected
        choices = {}
        for profile in profiles:
            if not isinstance(profile, dict):
                continue
            identifier, name = profile.get("id"), profile.get("name")
            if isinstance(identifier, str) and PROFILE_ID.fullmatch(identifier) and isinstance(name, str) and name.strip():
                choices[identifier] = name.strip()
        return choices

    async def validate_profile(self, profile_id):
        """Verify catalogue permission, which listing profiles alone does not prove."""
        result = await self._get("/api/v2/catalog?limit=1", profile_id)
        if result is None or not isinstance(result.get("items"), list):
            raise LookupRejected

    async def episode(self, item_id, profile_id):
        """Return only complete episode detail for the same catalogue item."""
        item = await self._get(f"/api/v2/catalog/items/{quote(item_id, safe='')}", profile_id)
        if item is None or item.get("content_id") != item_id or item.get("type") != "episode":
            return None
        series, title = item.get("series_title"), item.get("title")
        season, episode = item.get("season_number"), item.get("episode_number")
        if not all(isinstance(value, str) and value.strip() for value in (series, title)):
            return None
        if not all(type(value) is int and value >= 0 for value in (season, episode)):
            return None
        return {
            "media_series_title": series.strip(),
            "media_episode_title": title.strip(),
            "media_season": season,
            "media_episode": episode,
        }
