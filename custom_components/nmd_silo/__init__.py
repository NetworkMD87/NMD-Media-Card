"""Serve Silo episode details for the current Home Assistant media player."""

import re

import voluptuous as vol

from homeassistant.auth.permissions.const import POLICY_READ
from homeassistant.components import websocket_api
from homeassistant.core import callback
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.event import async_track_state_change_event

from .catalogue import Catalogue, LookupRejected, LookupUnavailable


DOMAIN = "nmd_silo"
_ACTIVE_STATES = {"playing", "paused", "buffering"}
_SILO_NAMES = {"silo", "silo tv", "silo android tv", "org.siloserver.silo"}
_MEDIA_PLAYER = re.compile(r"media_player\.[a-z0-9_]+\Z")
_ITEM_ID = re.compile(r"[^\s/?#\\\x00-\x1f\x7f]{1,512}")


def _playback(state):
    if state is None or state.state not in _ACTIVE_STATES:
        return None
    attributes = state.attributes
    if attributes.get("assumed_state") is True:
        return None
    app = next((" ".join(value.lower().split()) for value in (
        attributes.get("app_name"), attributes.get("app_id")
    ) if isinstance(value, str) and value.strip()), None)
    item = attributes.get("media_content_id")
    if app not in _SILO_NAMES or not isinstance(item, str) or not _ITEM_ID.fullmatch(item) or item in {".", ".."}:
        return None
    child = attributes.get("active_child")
    return (item, child if isinstance(child, str) and child.strip() else None)


async def async_setup(hass, config):
    """Register the read-only command for existing card rooms."""
    websocket_api.async_register_command(hass, _get_episode)
    return True


async def async_setup_entry(hass, entry):
    """Start the selected Silo account and catalogue profile."""
    if DOMAIN in hass.data:
        return False
    config = entry.data
    catalogue = Catalogue(async_get_clientsession(hass), config["server_url"], config["api_key"])
    hass.data[DOMAIN] = (entry.entry_id, catalogue, config["profile_id"])
    return True


async def async_unload_entry(hass, entry):
    """Invalidate outstanding lookups when setup is removed or reconfigured."""
    runtime = hass.data.get(DOMAIN)
    if runtime is not None and runtime[0] == entry.entry_id:
        hass.data.pop(DOMAIN)
    return True


@websocket_api.websocket_command({"type": "nmd_silo/episode", vol.Required("entity_id"): vol.Match(_MEDIA_PLAYER)})
@websocket_api.async_response
async def _get_episode(hass, connection, msg):
    entity_id = msg["entity_id"]
    message_id = msg["id"]
    if not connection.user.permissions.check_entity(entity_id, POLICY_READ):
        connection.send_error(message_id, "unauthorized", "You cannot read this media player")
        return

    runtime = hass.data.get(DOMAIN)
    current = _playback(hass.states.get(entity_id))
    if runtime is None or current is None:
        connection.send_result(message_id, None)
        return
    _, catalogue, profile_id = runtime
    item_id, child = current

    switched = False

    @callback
    def check_playback(event):
        nonlocal switched
        if _playback(event.data["new_state"]) != current:
            switched = True

    remove_listener = async_track_state_change_event(hass, entity_id, check_playback)
    result = None
    try:
        details = await catalogue.episode(item_id, profile_id)
        if details is not None:
            result = {"state": "ready", "attributes": {
                "source_entity": entity_id, "source_content_id": item_id,
                "source_active_child": child, **details,
            }}
    except LookupUnavailable:
        result = {"state": "retry"}
    except LookupRejected:
        pass
    finally:
        remove_listener()

    if not connection.user.permissions.check_entity(entity_id, POLICY_READ):
        connection.send_error(message_id, "unauthorized", "You cannot read this media player")
        return
    if hass.data.get(DOMAIN) is not runtime or _playback(hass.states.get(entity_id)) != current:
        result = None
    elif switched:
        # The card may have missed a round trip to another item. Discard this
        # reply but let it try again for the now-current playback.
        result = {"state": "retry"}
    connection.send_result(message_id, result)
