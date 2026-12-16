"""Offline tests for the Silo catalogue client and Home Assistant command."""

import asyncio
import importlib
import json
import sys
import unittest
from types import ModuleType, SimpleNamespace
from unittest.mock import AsyncMock, patch


def stub(name, **attributes):
    module = ModuleType(name)
    module.__dict__.update(attributes)
    return module


websocket = stub("homeassistant.components.websocket_api",
                 websocket_command=lambda schema: lambda handler: handler,
                 async_response=lambda handler: handler,
                 async_register_command=lambda hass, handler: hass.commands.append(handler))


class ConfigFlow:
    def __init_subclass__(cls, *, domain):
        cls.domain = domain

    async def async_set_unique_id(self, unique_id):
        self.unique_id = unique_id

    def _abort_if_unique_id_configured(self):
        pass

    def _get_reconfigure_entry(self):
        return self.reconfigure_entry

    def async_show_form(self, **fields):
        return {"type": "form", **fields}

    def async_create_entry(self, **fields):
        return {"type": "create_entry", **fields}

    def async_update_reload_and_abort(self, entry, **fields):
        return {"type": "reload", "entry": entry, **fields}

    def async_abort(self, **fields):
        return {"type": "abort", **fields}


def selector(config=None):
    return config


def field(name, **options):
    return (name, tuple(options.items()))


config_entries = stub("homeassistant.config_entries", ConfigFlow=ConfigFlow)
with patch.dict(sys.modules, {module.__name__: module for module in (
    stub("aiohttp", ClientError=type("ClientError", (Exception,), {}), ClientTimeout=SimpleNamespace),
    stub("voluptuous", Required=field, Optional=field, Schema=dict, Match=lambda pattern: pattern.fullmatch),
    stub("homeassistant", config_entries=config_entries),
    stub("homeassistant.auth.permissions.const", POLICY_READ="read"),
    stub("homeassistant.components", websocket_api=websocket),
    stub("homeassistant.core", callback=lambda callback: callback, HomeAssistant=object),
    stub("homeassistant.helpers.aiohttp_client", async_get_clientsession=lambda hass: hass.session),
    stub("homeassistant.helpers.event", async_track_state_change_event=lambda hass, player, callback:
         hass.subscribe(player, callback)),
    stub("homeassistant.helpers.selector", TextSelector=selector, TextSelectorConfig=SimpleNamespace,
         TextSelectorType=SimpleNamespace(PASSWORD="password"), SelectSelector=selector,
         SelectSelectorConfig=SimpleNamespace),
)}):
    integration = importlib.import_module("custom_components.nmd_silo")
    silo = importlib.import_module("custom_components.nmd_silo.catalogue")
    setup = importlib.import_module("custom_components.nmd_silo.config_flow")


ORIGIN = "https://silo.example.test"
PROFILE = {"id": "42", "name": "Main"}
EPISODE = {"content_id": "episode:one", "type": "episode", "series_title": "Example Show",
           "title": "Example Episode", "season_number": 0, "episode_number": 2}
DETAILS = {"media_series_title": "Example Show", "media_episode_title": "Example Episode",
           "media_season": 0, "media_episode": 2}


class Response:
    def __init__(self, payload, status=200):
        self.payload = payload
        self.status = status
        self.content = self

    async def __aenter__(self):
        return self

    async def __aexit__(self, *_):
        pass

    async def iter_chunked(self, _):
        yield json.dumps(self.payload).encode()


class Session:
    def __init__(self, *responses):
        self.responses = iter(responses)
        self.requests = []

    def get(self, url, **options):
        self.requests.append((url, options))
        return next(self.responses)


class HomeAssistant:
    def __init__(self, catalogue=None):
        self.states = {}
        self.subscribers = {}
        self.commands = []
        self.data = {} if catalogue is None else {"nmd_silo": ("entry", catalogue, "42")}

    def subscribe(self, entity, callback):
        callbacks = self.subscribers.setdefault(entity, [])
        callbacks.append(callback)
        return lambda: callbacks.remove(callback)

    def update(self, entity, content_id, state="playing", **attrs):
        state = SimpleNamespace(state=state, attributes={"app_name": "Silo", "media_content_id": content_id, **attrs})
        self.states[entity] = state
        for subscriber in self.subscribers.get(entity, []):
            subscriber(SimpleNamespace(data={"new_state": state}))


class Connection:
    def __init__(self, *readable):
        self.readable = set(readable)
        self.user = SimpleNamespace(permissions=SimpleNamespace(check_entity=self._can_read))
        self.results = []
        self.errors = []

    def _can_read(self, entity, policy):
        return policy == "read" and entity in self.readable

    def send_result(self, message_id, value):
        self.results.append((message_id, value))

    def send_error(self, message_id, code, message):
        self.errors.append((message_id, code, message))


class CatalogueTests(unittest.IsolatedAsyncioTestCase):
    def test_origin_rejects_credentials_and_non_https(self):
        self.assertEqual(silo.server_origin(ORIGIN + "/"), ORIGIN)
        for origin in ("http://silo.example.test", "https://user@server.test", "https://server.test/api",
                       "https://server.test:bad", "https://server.test?", "https://server.test/#fragment"):
            with self.subTest(origin=origin), self.assertRaises(ValueError):
                silo.server_origin(origin)

    async def test_profile_and_catalogue_validation_use_the_correct_gets(self):
        session = Session(Response({"items": [PROFILE, {"id": "bad/id", "name": "Bad"}]}),
                          Response({"items": []}), Response({**EPISODE, "poster_url": "private"}))
        client = silo.Catalogue(session, ORIGIN, "private-example-key")
        self.assertEqual(await client.profiles(), {"42": "Main"})
        await client.validate_profile("42")
        self.assertEqual(await client.episode("episode:one", "42"), DETAILS)
        self.assertEqual([url for url, _ in session.requests], [
            ORIGIN + "/api/v2/profiles", ORIGIN + "/api/v2/catalog?limit=1",
            ORIGIN + "/api/v2/catalog/items/episode%3Aone",
        ])
        self.assertNotIn("X-Profile-Id", session.requests[0][1]["headers"])
        for _, request in session.requests[1:]:
            self.assertFalse(request["allow_redirects"])
            self.assertEqual(request["headers"]["X-Profile-Id"], "42")
            self.assertEqual(request["headers"]["Authorization"], "Bearer private-example-key")

    async def test_catalogue_ignores_wrong_item_movies_and_incomplete_episodes(self):
        session = Session(Response({**EPISODE, "type": "movie"}),
                          Response({**EPISODE, "content_id": "episode:wrong"}),
                          Response({**EPISODE, "episode_number": False}))
        client = silo.Catalogue(session, ORIGIN, "key")
        for _ in range(3):
            self.assertIsNone(await client.episode("episode:one", "42"))

    async def test_access_is_checked_beyond_the_profile_list(self):
        client = silo.Catalogue(Session(Response({"items": [PROFILE]}), Response({}, 403)), ORIGIN, "key")
        self.assertEqual(await client.profiles(), {"42": "Main"})
        with self.assertRaises(silo.LookupRejected):
            await client.validate_profile("42")
        for status, error in ((302, silo.LookupRejected), (429, silo.LookupUnavailable), (503, silo.LookupUnavailable)):
            client = silo.Catalogue(Session(Response({}, status)), ORIGIN, "key")
            with self.assertRaises(error):
                await client.profiles()


class SetupTests(unittest.IsolatedAsyncioTestCase):
    @staticmethod
    def flow(*responses):
        flow = setup.NmdSiloConfigFlow()
        flow.hass = SimpleNamespace(session=Session(*responses))
        return flow

    async def test_profile_selection_checks_access_and_saves_single_account(self):
        flow = self.flow(Response({"items": [PROFILE]}), Response({"items": []}))
        form = await flow.async_step_user()
        self.assertEqual(form["data_schema"][field("api_key")].type, "password")
        profiles = await flow.async_step_user({"server_url": ORIGIN + "/", "api_key": "saved-private-key"})
        self.assertEqual(profiles["step_id"], "profile")
        self.assertEqual(profiles["data_schema"][field("profile_id")].options, [{"value": "42", "label": "Main"}])
        self.assertNotIn("saved-private-key", repr(profiles))
        entry = await flow.async_step_profile({"profile_id": "42"})
        self.assertEqual(entry["type"], "create_entry")
        self.assertEqual(entry["data"], {"server_url": ORIGIN, "api_key": "saved-private-key",
                                         "profile_id": "42", "profile_name": "Main"})

    async def test_invalid_origin_and_catalogue_access_hold_setup_open(self):
        flow = self.flow(Response({"items": [PROFILE]}), Response({}, 403))
        bad = await flow.async_step_user({"server_url": "http://silo.example.test", "api_key": "key"})
        self.assertTrue(bad["errors"])
        self.assertFalse(flow.hass.session.requests)
        await flow.async_step_user({"server_url": ORIGIN, "api_key": "key"})
        rejected = await flow.async_step_profile({"profile_id": "42"})
        self.assertEqual(rejected["type"], "form")
        self.assertEqual(rejected["errors"]["base"], "profile_access")

    async def test_reconfigure_does_not_reuse_or_display_key_for_a_new_origin(self):
        flow = self.flow(Response({"items": [PROFILE]}), Response({"items": []}))
        flow.reconfigure_entry = SimpleNamespace(data={"server_url": ORIGIN, "api_key": "old-private-key"})
        target = "https://other.example.test"
        rejected = await flow.async_step_reconfigure({"server_url": target, "api_key": ""})
        self.assertTrue(rejected["errors"])
        self.assertNotIn("old-private-key", repr(rejected))
        self.assertFalse(flow.hass.session.requests)
        await flow.async_step_reconfigure({"server_url": target, "api_key": "new-private-key"})
        updated = await flow.async_step_profile({"profile_id": "42"})
        self.assertEqual(updated["type"], "reload")
        self.assertEqual(updated["data"]["api_key"], "new-private-key")
        self.assertEqual(len(flow.hass.session.requests), 2)
        for url, options in flow.hass.session.requests:
            self.assertTrue(url.startswith(target + "/"))
            self.assertEqual(options["headers"]["Authorization"], "Bearer new-private-key")


class CommandTests(unittest.IsolatedAsyncioTestCase):
    async def test_setup_and_unload_register_and_remove_the_entry(self):
        hass = HomeAssistant()
        hass.session = Session()
        entry = SimpleNamespace(entry_id="entry", data={"server_url": ORIGIN, "api_key": "private-key", "profile_id": "42"})
        self.assertTrue(await integration.async_setup(hass, {}))
        self.assertEqual(hass.commands, [integration._get_episode])
        self.assertTrue(await integration.async_setup_entry(hass, entry))
        self.assertFalse(await integration.async_setup_entry(hass, entry))
        self.assertTrue(await integration.async_unload_entry(hass, entry))
        self.assertNotIn("nmd_silo", hass.data)

    async def test_auto_match_uses_only_the_current_state_and_respects_permissions(self):
        first, third = "media_player.first", "media_player.third"
        catalogue = SimpleNamespace(episode=AsyncMock(return_value=DETAILS))
        hass = HomeAssistant(catalogue)
        hass.update(first, "episode:other")
        hass.update(third, "episode:one", active_child="media_player.cast")
        connection = Connection(third)
        await integration._get_episode(hass, connection, {"id": 1, "entity_id": first})
        self.assertEqual(connection.errors[0][:2], (1, "unauthorized"))
        catalogue.episode.assert_not_awaited()
        await integration._get_episode(hass, connection, {"id": 2, "entity_id": third})
        catalogue.episode.assert_awaited_once_with("episode:one", "42")
        self.assertEqual(connection.results, [(2, {"state": "ready", "attributes": {
            "source_entity": third, "source_content_id": "episode:one", "source_active_child": "media_player.cast",
            **DETAILS,
        }})])
        self.assertFalse(hass.subscribers[third])

    async def test_late_results_and_permission_revocation_are_rejected(self):
        player = "media_player.room"
        for cause in ("item round trip", "disabled integration", "revoked permission"):
            with self.subTest(cause=cause):
                started, release = asyncio.Event(), asyncio.Event()

                async def lookup(*_):
                    started.set()
                    await release.wait()
                    return DETAILS

                hass = HomeAssistant(SimpleNamespace(episode=lookup))
                hass.update(player, "episode:one")
                connection = Connection(player)
                pending = asyncio.create_task(integration._get_episode(hass, connection, {"id": 1, "entity_id": player}))
                await started.wait()
                if cause == "item round trip":
                    hass.update(player, "episode:two")
                    hass.update(player, "episode:one")
                elif cause == "disabled integration":
                    await integration.async_unload_entry(hass, SimpleNamespace(entry_id="entry"))
                else:
                    connection.readable.clear()
                release.set()
                await pending
                if cause == "revoked permission":
                    self.assertEqual(connection.errors[0][:2], (1, "unauthorized"))
                    self.assertFalse(connection.results)
                elif cause == "item round trip":
                    self.assertEqual(connection.results, [(1, {"state": "retry"})])
                else:
                    self.assertEqual(connection.results, [(1, None)])
                self.assertFalse(hass.subscribers[player])

    async def test_non_silo_assumed_and_transient_playback_fall_back(self):
        player = "media_player.room"
        catalogue = SimpleNamespace(episode=AsyncMock(side_effect=[silo.LookupUnavailable, silo.LookupRejected]))
        hass = HomeAssistant(catalogue)
        connection = Connection(player)
        for attrs in ({"app_name": "Plex"}, {"assumed_state": True}):
            hass.update(player, "episode:one", **attrs)
            await integration._get_episode(hass, connection, {"id": 1, "entity_id": player})
        catalogue.episode.assert_not_awaited()
        hass.update(player, "episode:one", state="paused")
        await integration._get_episode(hass, connection, {"id": 2, "entity_id": player})
        await integration._get_episode(hass, connection, {"id": 3, "entity_id": player})
        self.assertEqual(connection.results, [(1, None), (1, None), (2, {"state": "retry"}), (3, None)])
