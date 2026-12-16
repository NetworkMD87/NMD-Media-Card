"""Set up one Silo catalogue account from the Home Assistant UI."""

from __future__ import annotations

from typing import Any

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.selector import (
    SelectSelector,
    SelectSelectorConfig,
    TextSelector,
    TextSelectorConfig,
    TextSelectorType,
)

from .catalogue import Catalogue, LookupRejected, LookupUnavailable, server_origin


DOMAIN = "nmd_silo"
CONF_SERVER_URL = "server_url"
CONF_API_KEY = "api_key"
CONF_PROFILE_ID = "profile_id"
CONF_PROFILE_NAME = "profile_name"
_UNIQUE_ID = "silo-household"


class NmdSiloConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a Silo server and the household profile used for card lookups."""

    VERSION = 1

    def __init__(self) -> None:
        self._server_url: str | None = None
        self._api_key: str | None = None
        self._profiles: dict[str, str] = {}
        self._reconfigure_entry: config_entries.ConfigEntry | None = None

    async def async_step_user(self, user_input: dict[str, Any] | None = None):
        """Collect the server URL and scoped API key, then verify profile access."""
        await self.async_set_unique_id(_UNIQUE_ID)
        self._abort_if_unique_id_configured()

        errors: dict[str, str] = {}
        if user_input is not None:
            origin = self._validated_origin(user_input[CONF_SERVER_URL])
            if origin is None:
                errors["base"] = "invalid_server_url"
            else:
                self._server_url = origin
                self._api_key = user_input[CONF_API_KEY].strip()
                if not self._api_key or any(character.isspace() for character in self._api_key):
                    errors["base"] = "invalid_auth"
                else:
                    error = await self._load_profiles()
                    if error:
                        errors["base"] = error
                    elif not self._profiles:
                        errors["base"] = "no_profiles"
                    else:
                        return await self.async_step_profile()

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema({
                vol.Required(CONF_SERVER_URL): TextSelector(),
                vol.Required(CONF_API_KEY): TextSelector(
                    TextSelectorConfig(type=TextSelectorType.PASSWORD)
                ),
            }),
            errors=errors,
        )

    async def async_step_profile(self, user_input: dict[str, Any] | None = None):
        """Let the owner choose which Silo profile can read episode details."""
        if user_input is not None:
            profile_id = user_input[CONF_PROFILE_ID]
            profile_name = self._profiles.get(profile_id)
            if profile_name is None:
                return self.async_abort(reason="profile_unavailable")

            errors: dict[str, str] = {}
            try:
                catalogue = Catalogue(
                    async_get_clientsession(self.hass), self._server_url, self._api_key
                )
                await catalogue.validate_profile(profile_id)
            except LookupRejected:
                errors["base"] = "profile_access"
            except LookupUnavailable:
                errors["base"] = "cannot_connect"
            if errors:
                return self._show_profile_form(errors)

            data = {
                CONF_SERVER_URL: self._server_url,
                CONF_API_KEY: self._api_key,
                CONF_PROFILE_ID: profile_id,
                CONF_PROFILE_NAME: profile_name,
            }
            if self._reconfigure_entry is not None:
                return self.async_update_reload_and_abort(
                    self._reconfigure_entry, data=data
                )

            return self.async_create_entry(title="Silo", data=data)

        return self._show_profile_form()

    async def async_step_reconfigure(self, user_input: dict[str, Any] | None = None):
        """Refresh the server/profile without showing the saved key."""
        self._reconfigure_entry = self._get_reconfigure_entry()
        saved_origin = self._validated_origin(self._reconfigure_entry.data[CONF_SERVER_URL])

        errors: dict[str, str] = {}
        if user_input is not None:
            origin = self._validated_origin(user_input[CONF_SERVER_URL])
            if origin is None:
                errors["base"] = "invalid_server_url"
            elif saved_origin is None:
                errors["base"] = "invalid_server_url"
            else:
                self._server_url = origin
                supplied_key = user_input.get(CONF_API_KEY, "").strip()
                if not supplied_key and origin != saved_origin:
                    errors["base"] = "key_required_for_server_change"
                elif supplied_key and any(character.isspace() for character in supplied_key):
                    errors["base"] = "invalid_auth"
                else:
                    self._api_key = supplied_key or self._reconfigure_entry.data[CONF_API_KEY]
                    error = await self._load_profiles()
                    if error:
                        errors["base"] = error
                    elif not self._profiles:
                        errors["base"] = "no_profiles"
                    else:
                        return await self.async_step_profile()

        return self.async_show_form(
            step_id="reconfigure",
            data_schema=vol.Schema({
                vol.Required(CONF_SERVER_URL, default=self._reconfigure_entry.data[CONF_SERVER_URL]): TextSelector(),
                vol.Optional(CONF_API_KEY): TextSelector(
                    TextSelectorConfig(type=TextSelectorType.PASSWORD)
                ),
            }),
            errors=errors,
        )

    @staticmethod
    def _validated_origin(value: str) -> str | None:
        try:
            return server_origin(value.strip())
        except ValueError:
            return None

    def _show_profile_form(self, errors: dict[str, str] | None = None):
        return self.async_show_form(
            step_id="profile",
            data_schema=vol.Schema({
                vol.Required(CONF_PROFILE_ID): SelectSelector(
                    SelectSelectorConfig(options=[
                        {"value": profile_id, "label": name}
                        for profile_id, name in self._profiles.items()
                    ])
                )
            }),
            errors=errors or {},
        )

    async def _load_profiles(self) -> str | None:
        """Test the supplied key with its permitted read-only profile request."""
        try:
            catalogue = Catalogue(
                async_get_clientsession(self.hass), self._server_url, self._api_key
            )
            self._profiles = await catalogue.profiles()
        except LookupRejected:
            return "invalid_auth"
        except LookupUnavailable:
            return "cannot_connect"
        return None
