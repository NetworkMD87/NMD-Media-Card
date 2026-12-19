# NMD Media Card roadmap

Last updated: 2026-12-19

## 🎯 Next up

The owner deferred [RM-026](#rm-026-stop-showing-live-progress-and-controls-while-disconnected) installed testing. The owner confirmed the card loaded after switching to `/local/nmd-media-card-playback-2026-12-19/nmd-media-card.js`. Termix output confirmed the uploaded ZIP checksum and extraction of all 14 files. Keep the previous folder for rollback to `/local/nmd-media-card-silo-setup-2026-11-24/nmd-media-card.js`.

[RM-022 — Silo playback controls](#rm-022-diagnose-and-resolve-silo-playback-controls) — **Paused at session end.** Recommended next check when testing resumes is to compare direct Cast pause and resume in another native app on the same test player. Check actual playback and Home Assistant feedback before choosing a workaround.

[RM-023](#rm-023-enrich-silo-titles-and-episode-details) and [RM-021](#rm-021-crop-right-edge-artwork-overlays) still need the remaining installed checks before cleanup. Next in the source investigation queue are [Plex](#rm-011-finish-plex-silo-and-emby-validation) and [TiviMate guide-tuning evidence](#rm-007-build-and-qualify-the-banner-observer). [Companion research](#rm-020-establish-what-adb-and-a-device-companion-can-observe) remains deferred.

---

## 📋 Current installation and artwork check

### RM-023: Enrich Silo titles and episode details

- [x] **Layout preview accepted — 18 November.** The owner approved the series title and compact season, episode and title line at both widths, with the artwork crop and no synopsis. Movies retain the title-only layout. [Preview evidence](VERIFICATION.md#silo-episode-preview-and-upstream-api-check--18-november-2026).
- [x] **Episode source verified — 18 November.** The catalogue supplied the missing fields for a matching player item. [Source check](VERIFICATION.md#living-room-silo-episode-source-check--18-november-2026).
- [x] **Saved-key lookup passed — 24 November.** The owner used the saved key and main profile for a read-only lookup of the current Living Room item. The returned ID matched and all four episode fields were present. [Scoped-key evidence](VERIFICATION.md#silo-catalogue-key-check--24-november-2026).
- [x] **One-time Home Assistant setup built and packaged locally — 24 November.** Add NMD Silo in Devices & services, enter the saved `catalog:read` key and choose the main profile. The card matches results to players already listed in `devices`. Local checks covered three configured rooms. [Local and package verification](VERIFICATION.md#one-time-silo-setup-and-automatic-room-matching--24-november-2026).
- [x] **Installed and configured — 16 December 2026.** The owner verified the backup and files, restarted Home Assistant, configured NMD Silo 0.2.0 and switched the dashboard module. [Installation evidence](VERIFICATION.md#installed-silo-setup).
- [x] **Episode and movie display — 16 December 2026.** Series changes updated the episode line and switching to a movie cleared it. The owner waived a separate second-room episode test. [Two-player evidence](VERIFICATION.md#simultaneous-silo-playback).
- [ ] **Complete installed acceptance.** Check missing fields, viewer profile switches, item/app changes, reconnects and late or failed lookups. Verify control targeting with [RM-012](#rm-012-qualify-snug-and-two-device-isolation). [RM-022](#rm-022-diagnose-and-resolve-silo-playback-controls) owns the separate pause fault.
- [ ] **Clean up after installed acceptance.** Once the owner confirms the integration and card work reliably and rollback is no longer needed, inventory the dated backup, staging files, uploaded ZIPs and older `www/nmd-media-card*` folders. Check dashboard and test references, confirm exact removal paths with the owner, remove only unused copies and verify the active card still loads.

### RM-021: Crop right-edge artwork overlays

- [x] **Implemented and preview accepted — 18 November.** At 455px desktop and 320px phone widths, the crop hid the simulated marks and held the logo, title and control in place. Unmarked artwork and wrapped titles also passed local checks. [Local preview evidence](VERIFICATION.md#right-edge-artwork-crop-preview--18-november-2026).
- [ ] **Installed acceptance:** check the original marked artwork on the installed dashboard. The local crop removed about 10% from the right edge of the marked sample. Tall, narrow cards can crop further to fill the artwork area.

---

## 🚧 Silo playback investigation

### RM-022: Diagnose and resolve Silo playback controls

- [x] **Compared playback routes — 16 December 2026.** Physical pause updated the card. Direct Android Play and Pause worked on the test device. [Device checks](VERIFICATION.md#silo-playback-control-tests).
- [ ] **Resolve Cast control failure.** Both card and direct HA commands left playback unchanged. The filtered log check was inconclusive. Compare another app before attributing the fault to Silo, Cast or HA. [Earlier pause investigation](VERIFICATION.md#silo-pause-investigation--19-october-2026) · [Latest results](VERIFICATION.md#silo-playback-control-tests).
- [ ] Before testing another player, confirm current entity availability and routing. [Control test](VERIFICATION.md#silo-pause-resume-point--19-october-2026).
- **API candidate — 3 November:** the server advertises pause/resume/stop/message/terminate, and the owner-selected Android TV session reports `has_playback_control: true`. No command was sent; neither successful control nor a fix for the Cast route is established. The server command path can end an unacknowledged session, so keep command qualification separate from metadata reads. [API evidence and limits](VERIFICATION.md#silo-api-metadata-feasibility--3-november-2026).
- [ ] Verify an existing control route through HA in an agreed test session. The inspected universal player uses Cast. Android TV Remote or ADB for controls with Cast metadata remains a proposal. No fallback or configuration change is approved.
  Done when: the cause or demonstrated transport limitation is documented, any separately approved correction is verified through the installed card for pause and resume, title/artwork/progress remain correct, and relevant existing playback controls still work. Keep unresolved app/device coverage explicit; local mock actions alone do not close this issue.

---

## 🔧 Audit findings awaiting fix approval

The 7 December audit used local simulations and Chrome. Both playback fixes passed 34 model tests and 36 Chrome checks on 19 December. Installed disconnect and reconnect testing remains open.

### RM-025: Prevent old programme details after an item change

- [x] **Installed check.** The owner confirmed the switch from a Silo episode to a SmartTube video worked as expected without stale details or progress.

- [x] **Fixed locally.** Staged Plex-to-Emby updates suppress inherited episode details and timing across repeated refreshes. Fresh titles and timing appear independently. Same-app resume and episode changes passed. [Media model](src/media-model.js) · [Regression tests](tests/media-model.test.js)

### RM-026: Stop showing live progress and controls while disconnected

- [ ] **Installed check deferred by owner.** Progress continued after 30 seconds in Firefox Network Monitor's Offline mode. A Home Assistant disconnect was never confirmed. Verify freezing, disabled controls and recovery during a confirmed disconnect when convenient.

- [x] **Fixed locally.** The dimmed card shows Disconnected, retains the last programme and artwork, freezes progress and blocks playback commands. Chrome checks covered a simulated minute offline, cached reconnect and fresh paused state restoring Resume. [Card lifecycle and controls](src/card.js) · [Browser checks](tests/browser.html)

### RM-027: Recover Silo lookups and report the right setup error

- [ ] Retry temporary failures for the same episode. A simulated HTTP 408 suppressed details until the item changed, while 503 retried successfully.
- [ ] Distinguish a wrong endpoint or malformed response from a rejected key during setup. Verify a revoked key prompts the owner once to reconnect the account, while movies and missing catalogue items fall back quietly. [Catalogue client](custom_components/nmd_silo/catalogue.py) · [Setup flow](custom_components/nmd_silo/config_flow.py)

### RM-028: Refresh episode details when Silo settings change

- [ ] In an open dashboard, discard cached details after a profile change or integration disable. Repeat the lookup when the integration becomes available again, even when the same episode remains paused. Cover both an old successful lookup and an empty result during reload. [Card lookup](src/card.js) · [Current refresh instructions](README.md#silo-episode-details)

### RM-029: Make room status and control errors accessible

- [ ] Separate room and state in idle announcements and include visible playback state and app in active-room button names. Verify both in the accessibility tree and with a screen reader. Local Chrome exposed “Living roomIdle” and omitted state and app from preview buttons.
- [ ] Raise service-error text contrast in the light preview from about 3.04:1 to at least 4.5:1 and check dark mode. Use RM-013 for installed theme and touch-device acceptance. [Card labels](src/card.js) · [Error styles](src/styles.js)

---

## 🧪 Remaining live acceptance

### RM-011: Finish Plex, Silo and Emby validation

- [x] **Rolled back Google Cast on both Shields — 16 December 2026.** Verified factory version `1.61.329909` on both. Keep Cast out of manual updates for now. [Shield evidence](VERIFICATION.md#shield-cast-reporting--16-december-2026).
- [x] **Playback reporting restored — 16 December 2026.** The owner verified title, artwork and advancing progress following the Cast entity repair. [Shield evidence](VERIFICATION.md#shield-cast-reporting--16-december-2026).
- **Silo:** [RM-023](#rm-023-enrich-silo-titles-and-episode-details) tracks installed metadata checks and [RM-022](#rm-022-diagnose-and-resolve-silo-playback-controls) tracks controls.
- [ ] **Investigate Emby metadata:** perform the same field/source comparison for movie and episode playback; record what the card can already use, what needs a bounded mapping change and what would require additional setup.
  Done when, for each app: record available/missing fields, source and app/device versions, freshness across item/app changes, and practical card uses with setup/access limitations. Prefer existing ordinary-user sources; document gaps without assuming unavailable data or approving new integrations, credentials, helpers or UI changes. Full Android/companion investigation remains deferred under RM-020.
- [ ] **Plex title source unresolved:** three owner-run HA readings and two serial-verified direct raw Cast checks on 12 October found empty titles and no recognised series/episode details. Movie and episode receiver replies both had movie metadata type, artwork/progress and a library metadata reference; no recognised title fields were found in custom data. This does not qualify every possible vendor field or other Android source. Existing standard Cast fields cannot supply titles in these samples; a lookup/setup decision remains separate. [Entity comparison](VERIFICATION.md#plex-movie-and-episode-ha-field-check--12-october-2026) · [Raw Cast evidence and limits](VERIFICATION.md#plex-raw-cast-status-check--12-october-2026).
  Earlier passive session-description/playback-UI sources were empty. Use RM-020 for full Android metadata/callback access; it remains deferred. Empty observations do not rule out every metadata key, and an overlay is not continuous delivery. [Earlier Plex evidence](VERIFICATION.md#plex-entity-comparison--11-october-2026) · [Source limits](VERIFICATION.md#plex-title-source-availability--11-october-2026).
- [ ] If existing sources are insufficient, seek a decision on protected known-item lookup using deliberately authorised credentials, explicit server/item association and server discovery; prefer an approved HA-side location. Never place tokens in dashboard configuration or extract artwork tokens.
  Done when: a movie and episode resolve correctly; inaccessible items, wrong servers and delayed results after device/app/session/item changes are rejected; failures preserve working artwork/progress/controls. Bind requests to device, app/session generation, server and item; titles, images, duration and friendly names are insufficient identifiers.
  Ordinary-user access is the priority. The separate non-admin account test is on hold; no account creation is required and shared-user compatibility remains unknown. Rank existing HA/Cast, known-item lookup, qualified Plex Companion timeline discovery/binding/authentication, fuller Android metadata where needed, then the admin-only HA integration as last fallback. No candidate is qualified. [Investigation and owner decisions](VERIFICATION.md#plex-ordinary-user-source-investigation--11-october-2026).
- [ ] **Awaiting installed HA testing:** exercise the RM-016 fix through actual Plex/Silo/Emby transitions, missing titles, playback controls and failure fallbacks; record app/device versions separately from synthetic checks.

### RM-012: Qualify Snug and two-device isolation

- [x] **Snug identity and Silo display verified — 16 December 2026.** The owner confirmed the playing state, title, artwork and progress after rollback. [Shield evidence](VERIFICATION.md#shield-cast-reporting--16-december-2026).
- [x] **Two-player display — 16 December 2026.** Room switching preserved independent progress, artwork and details. Ending one stream cleared its details while the other continued. [Installed checks](VERIFICATION.md#simultaneous-silo-playback).
- [ ] Check cross-app transitions, delayed responses and control isolation in a dedicated session. See [RM-022](#rm-022-diagnose-and-resolve-silo-playback-controls) for failed commands.
  Done when: simultaneous players, selection changes and delayed/duplicate/stale responses preserve metadata and explicit control targets, including any approved enrichment bound to its originating device/session.

### RM-013: Complete real dashboard and touch-device acceptance

- **Locally verified — 19 October:** approved title/artwork/control polish passed 27 model tests, 30 existing browser checks, focused font-failure/motion/control checks and independent code review. Installed functional and phone/tablet acceptance remain open; desktop appearance acceptance is recorded below. [Evidence](VERIFICATION.md#title-and-playback-polish--19-october-2026).
- **Installed appearance accepted; controls unresolved — 19 October:** after extracting all 14 files and following the resource switch/reload steps, owner screenshots show the updated title, brighter artwork, removed generic detail and translucent control; owner says it looks much better. This establishes desktop visual acceptance, not independent font/network verification. Pause failed in the owner's Silo test; [RM-022](#rm-022-diagnose-and-resolve-silo-playback-controls) owns that investigation. [Install handoff](VERIFICATION.md#polish-install-package--19-october-2026).
- [ ] **Awaiting installed phone/tablet testing:** qualify light/dark themes, room switching, multiple active rooms, realistic/long/missing metadata, unavailable entities and failing controls. Only initial desktop HA evidence exists.
- [ ] Qualify keyboard/screen-reader use, focus retention, touch targets and narrow layouts in installed HA; local 320px/44px checks do not establish physical or assistive-technology acceptance.
- [ ] Qualify HA lifecycle/reconfiguration/reconnect, pending/failed service calls, malformed/missing progress and timestamps, and actual app transitions with RM-016. Retain duplicate-action protection, explicit entity targets, image fallbacks and disconnect cleanup; add coverage only for newly reproduced gaps. No timer leak was found in the audit.

---

## 🔎 Deferred source investigation

### RM-020: Establish what ADB and a device companion can observe

- [ ] **Deferred by owner on 12 October:** resume only when requested. The owner is open to ADB or an installed diagnostic app, but no permanent helper is approved.
  At the 12 October deferral, only the ADB connection inventory had been read. Later bounded Silo observations are recorded under RM-011/RM-022; they do not reopen this broader investigation or approve a companion.
- [ ] Compare bounded ADB observations on the identity-verified intended Shield: full published media-session metadata, playback state/actions, app/context and interface nodes/markers. Print only safe fields; exclude raw dumps, credentials and private URLs.
  A dump summary may omit Android API fields; shell privileges may exceed ordinary-app access.
- [ ] If material questions remain, scope a minimal diagnostic companion to compare media-session callbacks and accessibility events/nodes with ordinary user-granted access. Measure event-driven delivery against periodic capture before claiming better speed or lower overhead.
  It would observe permitted data locally and report to HA without AI; installation cannot expose another app's private data, manufacture missing metadata or bypass Plex permissions.
- [ ] For TiviMate, test committed playing-channel identity after guide tuning without extra OK presses against RM-007's successful, unchanged and failed/cancelled cases. Catching short banners does not resolve bannerless tuning; focus alone is insufficient.
- [ ] For Plex, inspect title/series/episode, artwork, duration/position, playback state and usable item identity for a movie, episode and item/app transitions. Establish whether native data avoids separate server login; otherwise retain RM-011's lookup and shared-user limits.
- [ ] Qualify ordinary-user installation/pairing, notification/accessibility access, Android TV restricted settings, permission loss, reboot, sleep/wake and reconnect. Separate ADB-assisted grants from ordinary setup; check screen-reader/button-remapper coexistence, resource use and remote responsiveness under RM-018.
- [ ] Produce a capability matrix per app/device/version: fields/events, ADB versus ordinary-app access, permissions, timing, reliability, missing cases and setup cost. Keep current, last-observed and unknown data distinct; reject obsolete results and preserve RM-012 isolation.
  Decision gate: compare demonstrated value with installation/maintenance cost; recommend ADB only, a narrow companion, a hybrid or no viable source. Permanent services, HA pairing/authentication, central protected enrichment and new card behaviour need separate owner decisions.

---

## 📋 TiviMate delivery gates

The finite ADB-first trial was approved under [RM-006](#rm-006-decide-on-the-living-room-banner-observer-prototype). Further shared investigation is deferred under RM-020. Persistent collection depends on measured feasibility and safety; permanent helpers and new presentation require separate approval.

### RM-007: Build and qualify the banner observer

- [ ] **Partially evidenced; feasibility unresolved:** HA field transport, sampled guide rejection and one natural-banner away/return pair passed. Bannerless guide tuning, missed-switch rate, precise latency and remote responsiveness remain unqualified; a persistent collector is not implemented.
  [Field/parser evidence](VERIFICATION.md#actual-playback-banner-fields--11-october-2026) · [Guide checks and interruption limits](VERIFICATION.md#ha-channel-and-guide-check-preparation--11-october-2026) · [Manual-OK trial](VERIFICATION.md#first-finite-ha-channel-trial-result--11-october-2026) · [Natural-banner trial](VERIFICATION.md#direct-channel-tuning-ha-trial--11-october-2026).
- [ ] Resolve bannerless tuning before choosing a collector: compare successful guide tuning, browsing/unchanged return and failed/cancelled tuning in a synchronized finite trial using owner controls. Record actual playback, event times, banner visibility and candidate signals; establish whether the playing-channel marker is machine-readable and means successful playback.
  Done when: bounded cases produce zero false confirmed-current claims, with misses and latency reported; then extend to ordinary/rapid tuning, startup/reconnect, lost observations, app exit/sleep and pause across programme boundaries. Guide focus/closure, foreground app, audio restart and fresh UUIDs alone are insufficient. Record an access limitation if signals cannot distinguish the cases.
- [ ] Define attribution and compatibility: start unknown on startup/reconnect; retain observations as last observed; invalidate confirmation after missed changes, failed capture, app exit, sleep or disconnection; reject obsolete delayed results. Keep scheduled guide information separate from paused/time-shifted playback.
  Rank existing app/device playback evidence, banner-only last-observed information, an unapproved session/accessibility helper, then provider playback-session evidence. Catalogue/logo/guide endpoints do not identify the playing device/channel; helpers need a proven useful event/node. Record supported app/device/layout versions; TiviMate 5.3.3 samples do not qualify other versions.
  Dependencies: RM-020 owns access comparison; RM-018 gates sustained capture. Earlier unknown timings, missed-banner concerns and unexpected guide-test tuning remain in [verification history](VERIFICATION.md).

### RM-018: Qualify capture safety and viewing-data handling

- [ ] **Required before sustained capture:** bound the whole operation, including diagnostic calls, cancellation, failure and temporary-file cleanup. The eight-second dump timeout plus termination grace does not cover every call; the 30-second trial threshold only stops new starts.
- [ ] Prevent overlapping capture across scripts/ADB clients for one device; HA `mode: single` protects only its own script. Demonstrate scheduling from completion, failure backoff and bounded stopping. Agree and measure resource use and remote/playback responsiveness; capture spacing is not a CPU measurement or reliability result.
- [ ] Check screen-reader/button-remapper compatibility on supported versions. UI automation may suppress accessibility services; this is an unverified risk, not an observed Shield failure.
- [ ] Agree and verify minimal viewing-data retention and diagnostic output. Programme fields can enter HA responses, notifications and logs; credential filtering does not eliminate viewing-history concerns. Exclude credentials/private raw replies from saved evidence.
  Gates: regenerate and verify saved HA notification scripts with the locally verified RM-017 fix before another notification trial. Establish RM-007 feasibility before commissioning persistent collection. New collector and workflow decisions remain separate.

### RM-008: Match observed channels to provider entries

- [ ] **Awaiting RM-007 observation semantics:** establish explicit mappings, keep channel variants distinct and leave ambiguous matches unresolved. Disambiguate the two F1 UHD entries; matching names or schedules alone are insufficient.
  Done when: identified observations map unambiguously without claiming a catalogue match proves current playback. [Provider evidence](VERIFICATION.md#xtream-metadata-probe-preparation--11-october-2026).

### RM-009: Add local catalogue, logo and guide caching

- [ ] **Approach favoured; setup/backend decisions pending:** download a logo on first need, reuse shared images, retain cached images after refresh failure and agree catalogue/image refresh intervals and request limits.
  Cache guide listings for identified channels and scheduled now/next boundaries without claiming playback position; protect credentials outside public card configuration/logs and avoid rapid retries.
- [ ] Resolve transport and image-destination trust before authenticated live reuse of the [catalogue](scripts/research/xtream-logo-probe.py) and [logo](scripts/research/xtream-single-logo-probe.py) probes. HTTP/query credentials and provider logo URLs targeting local services are conditional risks, not observed leaks or backend vulnerabilities.
  Done when: an approved approach covers credentials, HTTPS/URL logging, redirects, sensitive local destinations, redacted failures/logs and focused checks; preserve intentional owner-configured private-server access and apply RM-018 retention requirements.

### RM-010: Connect confirmed observations and cached metadata to the card

- [ ] **Awaiting presentation approval:** agree channel-logo placement, programme/description/next-programme content and uncertainty handling while preserving the app logo and working play/pause.
  Done when: validated observations replace retained data correctly, gaps/app exit invalidate current attribution, and missing logos/guide entries, duplicate mappings, reconnects, paused/time-shifted content and cross-app changes have honest fallbacks.
  Dependencies: locally corrected RM-016, qualified RM-007 semantics, RM-008 mappings and agreed RM-009 caching. A retained banner cannot silently imply continuous current playback.

---

## 📦 Distribution after defect and compatibility checks

### RM-014: Prepare a supported distribution

- [ ] **Awaiting defect closure and live compatibility:** establish supported HA versions, installation/update/cache-refresh instructions and explicit metadata/research/device limitations. No stable release or HACS package exists.
- [ ] Verify supported packages include the entry module, imported `src/` modules and assets. Decide how to bundle the optional NMD Silo integration for distribution and qualify updates and cache refresh.
  Satoshi is available locally but excluded from Git under its redistribution restrictions. Resolve font distribution rights or document each user's own download before packaging; preserve the dashboard-font fallback. [Font notice](assets/NOTICE.md#local-title-font).
- [ ] Resolve TiviMate redistribution permission and include [asset notices](assets/NOTICE.md) and the restrictive custom [licence](LICENSE); local logo acceptance is not redistribution approval.
- [ ] Document reproducible maintainer/offline-research checks and prerequisites; reconcile claims with RM-016/RM-017 and separate local, native HA and physical-device evidence. No npm runtime dependencies were found; packaging does not justify a framework.
  Gates: close confirmed defects and qualify RM-011–RM-013. Publication requires a separate owner request; the source checkpoint is not a stable release.
- [x] **Verified the Silo source checkpoint — 16 December 2026.** All 77 local checks passed from a clean export of the staged files. All 19 tracked setup ZIP entries matched. [Checkpoint evidence](VERIFICATION.md#silo-source-checkpoint--16-december-2026).
- [ ] Reproduce the install package from a clean checkout once the font distribution decision above is settled. The owner ZIP includes a local Satoshi font excluded from Git.

---

## 💭 Later / proposed

### RM-024: Discover TVs and streaming players automatically

- [ ] **Requested — 24 November.** Automatically find eligible TV and streaming-player entities that Home Assistant already knows about, including rooms beyond the current configuration. Today, the `devices` list can hold any number of rooms, and each player is added manually. RM-023 automatically matches Silo details within that list. Plan a visual player selector before adding more rooms. Confirm the design before implementation.
  Done when: eligible players appear without editing YAML for each one, the same physical player appears once when Cast, Remote and Universal integrations overlap, unrelated speakers and helper entities are excluded, and existing explicit selections and control targets remain valid. Confirm room naming and how the owner can rename, exclude or override a detected player before implementation.

### RM-015: Decide on optional product improvements

- [ ] **Deferred — original NMD logo.** Replace the missing HA integration icon with original NMD artwork. Design pending.
- [ ] **Room selection proposal:** Let a newly playing room replace an automatically featured app-only room. Keep a room the user explicitly selected while it remains active. Agree the behavior before changing the [current selection rule](DESIGN-DECISIONS.md#first-local-implementation-boundaries).
- [ ] **Unapproved:** assess a visual card editor, extra controls, expansion and alternative layouts for many active devices. Rooms are still listed in the card YAML. The optional Silo connection has its own Home Assistant setup. [Design boundaries](DESIGN-DECISIONS.md#still-proposals-or-unresolved).
- [ ] After RM-020, assess optional companion benefits: faster playback/progress, other-app metadata, device pairing, connection/permission/freshness health, privacy-conscious diagnostics, supported playback/seek/next/previous actions and automation signals tied to confirmed playback.
  Prefer a small optional companion feeding the existing card only if evidence supports it; these are candidates, not promises. Broader interfaces, controls and workflows need separate scope/experience approval.

### RM-019: Measure update cost before considering optimisation

- [ ] **Lower-priority proposal:** profile realistic multi-room HA update traffic; the card rebuilds/hashes rooms on each update, but no performance problem was demonstrated.
  Done when: measured update/render cost and responsiveness justify any bounded optimisation while preserving lifecycle cleanup, room isolation and correctness. No speculative refactor.

---

## ✅ Completed checkpoints

### RM-017: Render research notification fields as literal text

- [x] **Locally verified — 12 October 2026.** Both notification generators render provider fields literally; 20 existing template/sequence tests, 24 rendered report cases, local Chrome checks and independent review passed.
  No injected links/images or browser requests; saved HA scripts remain unchanged and need regeneration before reuse. [Fix evidence and installed-HA limits](VERIFICATION.md#literal-research-notification-fields--12-october-2026).

### RM-016: Correct stale metadata across app changes

- [x] **Locally verified — 12 October 2026.** Corrected empty-gap provenance and independent artwork freshness; historical claims were reconciled.
  26 model and 30 browser checks plus independent model review passed; source is committed as `4c1bab6`. Installed HA acceptance remains under RM-011/RM-013. [Fix evidence](VERIFICATION.md#stale-metadata-correction--12-october-2026).
  The [staged item-change defect](#rm-025-prevent-old-programme-details-after-an-item-change) remains open.

### RM-006: Decide on the Living Room banner-observer prototype

- [x] **ADB-first finite trial approved — 11 October 2026.** Existing ADB access comes before helpers; measured benefit and manageable ordinary-user setup gate further choices.
  This approves the bounded trial direction, not a permanent helper or new presentation. [Trial evidence and limits](VERIFICATION.md#adb-first-capture-trial--11-october-2026).

### RM-005: Commit and push the source/research checkpoint

- [x] **Completed — 11 October 2026.** [Commit 473deff](https://github.com/NetworkMD87/NMD-Media-Card/commit/473deff4d849a962737ce74b12d5d15e2b41d86d) reached `main`; 19 source and 29 mocked-network research checks passed.
  Credentials/private captures were excluded; no helper or stable release was delivered. [Checkpoint evidence](VERIFICATION.md#follow-up-architecture-investigation--11-october-2026).

### RM-004: Establish bounded TiviMate/provider metadata feasibility

- [x] **Bounded investigation completed — 11 October 2026.** Playback-banner text is readable; guide focus is not playback identity. Provider catalogue/logo/guide were owner-verified.
  Automatic tracking is unresolved. [Device evidence](VERIFICATION.md#channel-association-banner-freshness-and-logos--11-october-2026) · [Provider evidence](VERIFICATION.md#xtream-metadata-probe-preparation--11-october-2026).

### RM-003: Add the requested app logos and remove duplicate app headings

- [x] **Completed — 11 October 2026.** Selected rounded TiviMate symbol, Silo icon and existing Plex/Emby assets were included; 19 model and 25 browser checks passed.
  Owner confirmed TiviMate's live appearance. Broader playback and compatibility are tracked in RM-011. [Logo evidence](VERIFICATION.md#official-logo-revision--11-october-2026).

### RM-002: Install and mount the card in Living Room Home Assistant

- [x] **Completed — 11 October 2026.** Owner confirmed registration and live idle/Plex/TiviMate rendering; TiviMate pause/resume worked.
  Broader device/app acceptance remains open. [Live evidence](VERIFICATION.md#owner-assisted-live-checks--11-october-2026-in-progress).

### RM-001: Implement the approved compact multi-room card locally

- [x] **Completed locally — 7 October 2026.** Featured room, active-room previews, honest fallbacks and supported controls passed initial automated/browser checks.
  Local sample evidence only. [Details](VERIFICATION.md#passed).

---

## 🗂️ Supporting records

[Verification and historical trial results](VERIFICATION.md) · [11 October audit](codex://threads/01a12c22-2438-7e90-a190-68fa3ff85f2e) · [Approved design](DESIGN-DECISIONS.md) · [Current setup](README.md) · [Research scripts and finite-trial instructions](scripts/research/README.md) · [Asset notices](assets/NOTICE.md).

Research references: [Android sandbox](https://source.android.com/docs/security/app-sandbox), [media-session access](https://developer.android.com/reference/android/media/session/MediaSessionManager), [metadata callbacks](https://developer.android.com/reference/android/media/session/MediaController.Callback), [accessibility observations](https://developer.android.com/reference/android/accessibilityservice/AccessibilityService), [restricted settings](https://support.google.com/android/answer/12623953), [background-service restrictions](https://developer.android.com/develop/background-work/services/fgs/restrictions-bg-start).

Historical local checks missed RM-016/RM-017 and never established live acceptance. Detailed counts, timing uncertainties and failed/limited attempts remain in VERIFICATION.md and the audit. Keep dates, evidence, blockers and next actions current after authorised work; roadmap updates grant no implementation or publication authority. Stream proxying/transcoding, VPN features and unrelated device changes remain out of scope.
