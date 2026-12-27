# NMD Media Card roadmap

Last updated: 2026-12-27

## 🎯 Next up

**Companion** — [RM-031](#rm-031-prototype-native-playback-events) passed local and emulator checks. The revised build accepts only a synthetic player. Before the [next physical trial](#rm-020-establish-what-adb-and-a-device-companion-can-observe), agree the test window and temporary access with the owner, then prepare a TiviMate-only build. No device access remains.

**When viewing can be interrupted** — Check [missing Plex artwork](#rm-011-finish-plex-silo-and-emby-validation) on the configured player and active child, then finish [installed card checks](#rm-030-optimise-bundled-assets).

**Public repository** — The [performance and privacy changes](#rm-032-review-publication-scope) are on `main`. The companion remains a local prototype. [Asset distribution rights](#rm-014-prepare-a-supported-distribution) remain unresolved.

**On hold** — [Silo controls](#rm-022-diagnose-and-resolve-silo-playback-controls) and [installed disconnect testing](#rm-026-stop-showing-live-progress-and-controls-while-disconnected) await separate test windows. [Open audit fixes](#rm-027-recover-silo-lookups-and-report-the-right-setup-error) need approval.

---

## 🧪 Companion prototype

### RM-031: Prototype native playback events

- [x] **Feasibility — 27 December 2026.** The [snapshot diagnostic](VERIFICATION.md#physical-tivimate-diagnostic--27-december-2026) exposed programme and channel candidates. The [artwork sample](VERIFICATION.md#physical-artwork-sample--27-december-2026) established a channel logo only.
- [x] **Initial prototype — 27 December 2026.** 390 model assertions passed. The disposable Android TV verified playback callbacks, session changes, revocation and reconnect. [Initial automated and emulator evidence](VERIFICATION.md#companion-prototype--27-december-2026).
- [x] **Passive physical trial — 27 December 2026.** One playing session supplied initial fields. No callbacks arrived during 15 minutes of unchanged playback. Grant revocation and removal verified. [Evidence and limits](VERIFICATION.md#passive-companion-trial--27-december-2026).
- [x] **Local hardening — 27 December 2026.** 449 model assertions passed. The emulator verified metadata-first startup, rapid changes, permission recovery, short sleep/wake and cold restart. [Regression and workload evidence](VERIFICATION.md#companion-hardening--27-december-2026).
- [x] **Integration options reviewed — 27 December 2026.** A separate read-only player per paired device is a [proposal](#rm-015-decide-on-optional-product-improvements). No Home Assistant integration or control changes were made in this prototype.
- [ ] Compare the [physical switch results and remaining cases](#rm-020-establish-what-adb-and-a-device-companion-can-observe) before choosing a permanent design. Transport, pairing, retention, controls and retirement of existing paths need separate decisions.

---

## ⚙️ Local performance work

### RM-019: Measure update cost before considering optimisation

- [x] **Published in `37542f2` — 27 December 2026.** Unrelated updates and timer ticks now skip device builds. Timers suspend offscreen and when playback cannot advance. [Local measurements and tests](VERIFICATION.md#card-performance-and-assets--27-december-2026).

### RM-030: Optimise bundled assets

- [x] **Local assets only — 27 December 2026.** The 14-file local ZIP was 58% smaller than the previous package. Four app icons checked at two widths and four densities. [Package and rendering evidence](VERIFICATION.md#card-performance-and-assets--27-december-2026).
- [x] **Installation — 27 December 2026.** The owner verified the 14-file package checksum and extraction and confirmed switching the dashboard resource.
- [x] **Installed idle view — 27 December 2026.** The card matched the configured player’s Off state during confirmed playback. A separate [ADB player reported playing](VERIFICATION.md#tivimate-session-and-player-routing--27-december-2026).
- [x] **ADB preview — 27 December 2026.** The owner cancelled the temporary preview after confirming the playing state, TiviMate icon and TV image. Programme and progress were unavailable. No control action verified.
- [x] **Plex logo — 27 December 2026.** Two installed screenshots show the logo, Playing, distinct titles and timing. Both lack backdrop artwork. [Evidence](VERIFICATION.md#installed-plex-artwork--27-december-2026).
- [ ] **Active checks pending.** Verify the optimised Silo and Emby logos, room switching and progress after a hidden dashboard returns. Check pause/resume only when viewing can be interrupted.

---

## 📋 Current installation and artwork check

See [RM-030](#rm-030-optimise-bundled-assets) for the current installation.

### RM-023: Enrich Silo titles and episode details

- [x] **Layout preview accepted — 18 November.** The owner approved the series title and compact season, episode and title line at both widths, with the artwork crop and no synopsis. Movies retain the title-only layout. [Preview evidence](VERIFICATION.md#silo-episode-preview-and-upstream-api-check--18-november-2026).
- [x] **Episode source verified — 18 November.** The catalogue supplied the missing fields for a matching player item. [Source check](VERIFICATION.md#silo-episode-source-check--18-november-2026).
- [x] **Saved-key lookup passed — 24 November.** The owner used the saved key and main profile for a read-only lookup of the current test item. The returned ID matched and all four episode fields were present. [Scoped-key evidence](VERIFICATION.md#silo-catalogue-key-check--24-november-2026).
- [x] **Local setup verified — 24 November 2026.** Automatic Silo matching covered three configured rooms. [Local and package verification](VERIFICATION.md#one-time-silo-setup-and-automatic-room-matching--24-november-2026).
- [x] **Installed and configured — 16 December 2026.** The owner verified the backup and files, restarted Home Assistant, configured NMD Silo 0.2.0 and switched the dashboard module. [Installation evidence](VERIFICATION.md#installed-silo-setup).
- [x] **Episode and movie display — 16 December 2026.** Series changes updated the episode line and switching to a movie cleared it. The owner waived a separate second-room episode test. [Two-player evidence](VERIFICATION.md#simultaneous-silo-playback).
- [ ] **Complete installed acceptance.** Check missing fields, viewer profile switches, item/app changes, reconnects and late or failed lookups. Verify control targeting with [RM-012](#rm-012-qualify-two-device-isolation). [RM-022](#rm-022-diagnose-and-resolve-silo-playback-controls) owns the separate pause fault.
- [ ] **After installed acceptance**, verify recovery needs and active references before requesting approval to remove unused installation copies. Recheck the active card after any approved cleanup.

### RM-021: Crop right-edge artwork overlays

- [x] **Implemented and preview accepted — 18 November.** At 455px desktop and 320px phone widths, the crop hid the simulated marks and held the logo, title and control in place. Unmarked artwork and wrapped titles also passed local checks. [Local preview evidence](VERIFICATION.md#right-edge-artwork-crop-preview--18-november-2026).
- [ ] **Installed acceptance:** check the original marked artwork on the installed dashboard. The local crop removed about 10% from the right edge of the marked sample. Tall, narrow cards can crop further to fill the artwork area.

---

## 🚧 Silo playback investigation

### RM-022: Diagnose and resolve Silo playback controls

- [x] **Compared playback routes — 16 December 2026.** Physical pause updated the card. Direct Android Play and Pause worked on the test device. [Device checks](VERIFICATION.md#silo-playback-control-tests).
- [ ] **Paused pending an agreed test window.** Compare another app before attributing failed card and direct HA commands to Silo, Cast or HA. The log check was inconclusive. [Earlier investigation](VERIFICATION.md#silo-pause-investigation--19-october-2026) · [Latest results](VERIFICATION.md#silo-playback-control-tests).
- [ ] Before testing another player, confirm current entity availability and routing. [Control test](VERIFICATION.md#silo-pause-resume-point--19-october-2026).
- **API candidate — 3 November:** the server advertises pause/resume/stop/message/terminate, and the owner-selected Android TV session reports `has_playback_control: true`. No command was sent; neither successful control nor a fix for the Cast route is established. The server command path can end an unacknowledged session, so keep command qualification separate from metadata reads. [API evidence and limits](VERIFICATION.md#silo-api-metadata-feasibility--3-november-2026).
- [ ] Verify an existing control route through HA in an agreed test session. The inspected universal player uses Cast. Android TV Remote or ADB for controls with Cast metadata remains a proposal. No fallback or configuration change is approved.
  Done when: the cause or demonstrated transport limitation is documented, any separately approved correction is verified through the installed card for pause and resume, title/artwork/progress remain correct, and relevant existing playback controls still work. Keep unresolved app/device coverage explicit; local mock actions alone do not close this issue.

---

## 🔧 Audit fixes and remaining approvals

The 7 December audit used local simulations and Chrome. The RM-025 and RM-026 fixes were committed in `62c4bd2` on 19 December after 34 model tests and 36 Chrome checks. RM-027 through RM-029 still need implementation approval.

### RM-025: Prevent old programme details after an item change

- [x] **Installed check.** The owner confirmed the switch from a Silo episode to a SmartTube video worked as expected without stale details or progress.

- [x] **Regression verified.** Multi-step Plex-to-Emby updates suppress inherited episode details and timing across repeated refreshes. Fresh titles and timing appear independently. Same-app resume and episode changes passed. [Media model](src/media-model.js) · [Regression tests](tests/media-model.test.js)

### RM-026: Stop showing live progress and controls while disconnected

- [ ] **Installed check deferred by owner.** Progress continued after 30 seconds in Firefox Network Monitor's Offline mode. A Home Assistant disconnect was never confirmed. Verify freezing, disabled controls and recovery during a confirmed disconnect when convenient.

- [x] **Regression verified.** The dimmed card shows Disconnected, retains the last programme and artwork, freezes progress and blocks playback commands. Chrome checks covered a simulated minute offline, cached reconnect and fresh paused state restoring Resume. [Card lifecycle and controls](src/card.js) · [Browser checks](tests/browser.html)

### RM-027: Recover Silo lookups and report the right setup error

- [ ] Retry temporary failures for the same episode. A simulated HTTP 408 suppressed details until the item changed, while 503 retried successfully.
- [ ] Distinguish a wrong endpoint or malformed response from a rejected key during setup. Verify a revoked key prompts the owner once to reconnect the account, while movies and missing catalogue items fall back quietly. [Catalogue client](custom_components/nmd_silo/catalogue.py) · [Setup flow](custom_components/nmd_silo/config_flow.py)

### RM-028: Refresh episode details when Silo settings change

- [ ] In an open dashboard, discard cached details after a profile change or integration disable. Repeat the lookup when the integration becomes available again, even when the same episode remains paused. Cover both an old successful lookup and an empty result during reload. [Card lookup](src/card.js) · [Current refresh instructions](README.md#silo-episode-details)

### RM-029: Make room status and control errors accessible

- [ ] Separate room and state in idle announcements and include visible playback state and app in active-room button names. Verify both in the accessibility tree and with a screen reader. Local Chrome exposed a room name joined directly to “Idle” and omitted state and app from preview buttons.
- [ ] Raise service-error text contrast in the light preview from about 3.04:1 to at least 4.5:1 and check dark mode. Use RM-013 for installed theme and touch-device acceptance. [Card labels](src/card.js) · [Error styles](src/styles.js)

---

## 🧪 Remaining live acceptance

### RM-011: Finish Plex, Silo and Emby validation

- [x] **Rolled back Google Cast on both Shields — 16 December 2026.** Verified factory version `1.61.329909` on both. Keep Cast out of manual updates for now. [Shield evidence](VERIFICATION.md#shield-cast-reporting--16-december-2026).
- [x] **Playback reporting restored — 16 December 2026.** The owner verified title, artwork and advancing progress following the Cast entity repair. [Shield evidence](VERIFICATION.md#shield-cast-reporting--16-december-2026).
- **Silo:** [RM-023](#rm-023-enrich-silo-titles-and-episode-details) tracks installed metadata checks and [RM-022](#rm-022-diagnose-and-resolve-silo-playback-controls) tracks controls.
- [ ] **Investigate Emby metadata:** perform the same field/source comparison for movie and episode playback; record what the card can already use, what needs a bounded mapping change and what would require additional setup.
  Done when, for each app: record available/missing fields, source and app/device versions, freshness across item/app changes, and practical card uses with setup/access limitations. Prefer existing ordinary-user sources; document gaps without assuming unavailable data or approving new integrations, credentials, helpers or UI changes. [RM-020](#rm-020-establish-what-adb-and-a-device-companion-can-observe) tracks separate diagnostic and companion checks.
- [ ] **Plex artwork and title source.** Two [recent installed samples](VERIFICATION.md#installed-plex-artwork--27-december-2026) showed titles without artwork. Compare picture availability on the configured player and active child before investigating filtering or loading. October [entity readings](VERIFICATION.md#plex-movie-and-episode-ha-field-check--12-october-2026) and [Cast responses](VERIFICATION.md#plex-raw-cast-status-check--12-october-2026) showed artwork without usable titles. The source of the difference remains unknown.
  Earlier passive session-description/playback-UI sources were empty. Compare native Plex fields under RM-020 when a test session is agreed. Empty observations do not rule out every metadata key, and an overlay is not continuous delivery. [Earlier Plex evidence](VERIFICATION.md#plex-entity-comparison--11-october-2026) · [Source limits](VERIFICATION.md#plex-title-source-availability--11-october-2026).
- [ ] If existing sources are insufficient, seek a decision on protected known-item lookup using deliberately authorised credentials, explicit server/item association and server discovery; prefer an approved HA-side location. Never place tokens in dashboard configuration or extract artwork tokens.
  Done when: a movie and episode resolve correctly; inaccessible items, wrong servers and delayed results after device/app/session/item changes are rejected; failures preserve working artwork/progress/controls. Bind requests to device, app/session generation, server and item; titles, images, duration and friendly names are insufficient identifiers.
  Ordinary-user access is the priority. The separate non-admin account test is on hold; no account creation is required and shared-user compatibility remains unknown. Rank existing HA/Cast, known-item lookup, qualified Plex Companion timeline discovery/binding/authentication, fuller Android metadata where needed, then the admin-only HA integration as last fallback. No candidate is qualified. [Investigation and owner decisions](VERIFICATION.md#plex-ordinary-user-source-investigation--11-october-2026).
- [ ] **Awaiting installed HA testing:** exercise the RM-016 fix through actual Plex/Silo/Emby transitions, missing titles, playback controls and failure fallbacks; record app/device versions separately from synthetic checks.

### RM-012: Qualify two-device isolation

- [x] **Second player identity and Silo display verified — 16 December 2026.** The owner confirmed the playing state, title, artwork and progress after rollback. [Shield evidence](VERIFICATION.md#shield-cast-reporting--16-december-2026).
- [x] **Two-player display — 16 December 2026.** Room switching preserved independent progress, artwork and details. Ending one stream cleared its details while the other continued. [Installed checks](VERIFICATION.md#simultaneous-silo-playback).
- [ ] Check cross-app transitions, delayed responses and control isolation in a dedicated session. See [RM-022](#rm-022-diagnose-and-resolve-silo-playback-controls) for failed commands.
  Done when: simultaneous players, selection changes and delayed/duplicate/stale responses preserve metadata and explicit control targets, including any approved enrichment bound to its originating device/session.

### RM-013: Complete real dashboard and touch-device acceptance

- [x] **Locally verified — 19 October:** approved title/artwork/control polish passed 27 model tests, 30 existing browser checks, focused font-failure/motion/control checks and independent code review. Installed functional and phone/tablet acceptance remain open; desktop appearance acceptance is recorded below. [Evidence](VERIFICATION.md#title-and-playback-polish--19-october-2026).
- [x] **Installed desktop appearance accepted — 19 October 2026.** The owner confirmed the visual changes. Font loading was not independently verified. [Installation evidence](VERIFICATION.md#polish-install-package--19-october-2026) · [Unresolved controls](#rm-022-diagnose-and-resolve-silo-playback-controls).
- [ ] **Awaiting installed phone/tablet testing:** qualify light/dark themes, room switching, multiple active rooms, realistic/long/missing metadata, unavailable entities and failing controls.
- [ ] Qualify keyboard/screen-reader use, focus retention, touch targets and narrow layouts in installed HA; local 320px/44px checks do not establish physical or assistive-technology acceptance.
- [ ] Qualify HA lifecycle/reconfiguration/reconnect, pending/failed service calls, malformed/missing progress and timestamps, and actual app transitions with RM-016. Retain duplicate-action protection, explicit entity targets, image fallbacks and disconnect cleanup; add coverage only for newly reproduced gaps. No timer leak was found in the audit.

---

## 🔎 Native session investigation

### RM-020: Establish what ADB and a device companion can observe

- [x] **Native session observed — 27 December 2026.** TiviMate 6.0.0 exposed programme and channel in the Android summary. The configured master was off while the ADB player reported playing. [Evidence and limits](VERIFICATION.md#tivimate-session-and-player-routing--27-december-2026).
- [x] **Built NMD Media Diagnostic 0.1 locally — 27 December 2026.** Signed test APK, 29 Java checks and synthetic Android TV report verified. No release. [Evidence](VERIFICATION.md#diagnostic-apk--27-december-2026).
- [x] **First physical TiviMate sample — 27 December 2026.** All ten keys enumerated on a verified Shield. Notification access revoked and APK removal verified. [Results and limits](VERIFICATION.md#physical-tivimate-diagnostic--27-december-2026).
- [x] **Inspect five artwork fields — 27 December 2026.** Two identical embedded channel logos and three matching HTTPS references. Access revoked and APK removed. [Physical sample and limits](VERIFICATION.md#physical-artwork-sample--27-december-2026).
- [x] **Owner-led switch and return — 27 December 2026.** One TiviMate session reported two channel, title and artwork changes. Access and APK removed. [Evidence and limits](VERIFICATION.md#companion-channel-switch--27-december-2026).
- [ ] Check a natural programme boundary, missed changes and callback timing before making freshness or performance claims. Keep accessibility events, interface markers and periodic capture as separate research requiring approval. Exclude raw dumps, credentials and private URLs.
- [ ] **Next owner-led TiviMate test.** Compare a successful guide tune without extra OK presses, browsing without a switch and a cancelled or failed tune. Match callbacks to owner-confirmed playback. Record false positives, misses and delay against [RM-007](#rm-007-build-and-qualify-the-banner-observer). Treat indistinguishable outcomes as unknown.
- [ ] For Plex, inspect title/series/episode, artwork, duration/position, playback state and usable item identity for a movie, episode and item/app transitions. Establish whether native data avoids separate server login; otherwise retain RM-011's lookup and shared-user limits.
- [ ] Qualify ordinary-user installation, pairing, access restrictions, permission recovery, reboot, sustained sleep/wake and reconnect on physical devices. The [emulator checks](VERIFICATION.md#companion-hardening--27-december-2026) used temporary ADB-assisted access. Check screen-reader and button-remapper coexistence, resource use and remote responsiveness under RM-018.
- [ ] Produce a capability matrix per app/device/version: fields/events, ADB versus ordinary-app access, permissions, timing, reliability, missing cases and setup cost. Keep current, last-observed and unknown data distinct; reject obsolete results and preserve RM-012 isolation.
  Decision gate: compare demonstrated value with installation/maintenance cost; recommend ADB only, a narrow companion, a hybrid or no viable source. Permanent services, HA pairing/authentication, central protected enrichment and new card behaviour need separate owner decisions.

---

## 📋 TiviMate delivery gates

The [finite ADB trial](#rm-006-decide-on-the-banner-observer-prototype) and [native session checks](#rm-020-establish-what-adb-and-a-device-companion-can-observe) are separate evidence. Neither establishes reliable bannerless tuning. Persistent collection and presentation changes need separate approval.

### RM-007: Build and qualify the banner observer

- [ ] **Partially evidenced; feasibility unresolved:** HA field transport, sampled guide rejection and one natural-banner away/return pair passed. Bannerless guide tuning, missed-switch rate, precise latency and remote responsiveness remain unqualified; a persistent collector is not implemented.
  [Field/parser evidence](VERIFICATION.md#actual-playback-banner-fields--11-october-2026) · [Guide checks and interruption limits](VERIFICATION.md#ha-channel-and-guide-check-preparation--11-october-2026) · [Manual-OK trial](VERIFICATION.md#first-finite-ha-channel-trial-result--11-october-2026) · [Natural-banner trial](VERIFICATION.md#direct-channel-tuning-ha-trial--11-october-2026).
- [ ] Resolve bannerless tuning before choosing a collector: compare successful guide tuning, browsing/unchanged return and failed/cancelled tuning in a synchronized finite trial using owner controls. Record actual playback, event times, banner visibility and candidate signals; establish whether the playing-channel marker is machine-readable and means successful playback.
  Done when: bounded cases produce zero false confirmed-current claims, with misses and latency reported; then extend to ordinary/rapid tuning, startup/reconnect, lost observations, app exit/sleep and pause across programme boundaries. Guide focus/closure, foreground app, audio restart and fresh UUIDs alone are insufficient. Record an access limitation if signals cannot distinguish the cases.
- [ ] Define attribution and compatibility: start unknown on startup/reconnect; retain observations as last observed; invalidate confirmation after missed changes, failed capture, app exit, sleep or disconnection; reject obsolete delayed results. Keep scheduled guide information separate from paused/time-shifted playback.
  Rank existing app/device playback evidence, banner-only last-observed information, the diagnostic session signal or a separately approved accessibility helper, then provider playback-session evidence. Catalogue/logo/guide endpoints do not identify the playing device/channel; helpers need a proven useful event/node. Record supported app/device/layout versions; TiviMate 5.3.3 samples do not qualify other versions.
  Dependencies: RM-020 owns access comparison; RM-018 gates sustained capture. Earlier unknown timings, missed-banner concerns and unexpected guide-test tuning remain in [verification history](VERIFICATION.md).

### RM-018: Qualify capture safety and viewing-data handling

- [ ] **Required before sustained capture:** bound the whole operation, including diagnostic calls, cancellation, failure and temporary-file cleanup. The eight-second dump timeout plus termination grace does not cover every call; the 30-second trial threshold only stops new starts.
- [ ] Prevent overlapping capture across scripts/ADB clients for one device; HA `mode: single` protects only its own script. Demonstrate scheduling from completion, failure backoff and bounded stopping. Agree and measure resource use and remote/playback responsiveness; capture spacing is not a CPU measurement or reliability result.
- [ ] Check screen-reader/button-remapper compatibility on supported versions. UI automation may suppress accessibility services; this is an unverified risk, not an observed Shield failure.
- [ ] Agree and verify minimal viewing-data retention and diagnostic output. Programme fields can enter HA responses, notifications and logs; credential filtering does not eliminate viewing-history concerns. Exclude credentials/private raw replies from saved evidence.
  Gates: regenerate and verify saved HA notification scripts with the locally verified RM-017 fix before another notification trial. Establish RM-007 feasibility before commissioning persistent collection. New collector and workflow decisions remain separate.

### RM-008: Match observed channels to provider entries

- [ ] **Awaiting RM-007 observation semantics:** establish explicit mappings, keep channel variants distinct and leave ambiguous matches unresolved. Disambiguate the two matching catalogue entries; matching names or schedules alone are insufficient.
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

### RM-032: Review publication scope

- [x] **Scope reviewed — 27 December 2026.** Proposed only the card, media model and browser tests. No sensitive markers found in those additions. The three approved files were pushed to main in [37542f2](https://github.com/NetworkMD87/NMD-Media-Card/commit/37542f22472de74c1293531414e47a68198e61c3). No push workflow ran.
- [x] **Privacy cleanup published — 27 December 2026.** [6f8201f](https://github.com/NetworkMD87/NMD-Media-Card/commit/6f8201fca6ee835ecce5c2903f9c031f5776c107) generalised examples, documentation and fixtures. The candidate passed 34 model tests, 42 browser checks and 131 link checks. Earlier revisions remain accessible.
- [x] **Initial companion findings published — 27 December 2026.** [bbbd84a](https://github.com/NetworkMD87/NMD-Media-Card/commit/bbbd84a2dfefe2b5ed5ce931228804573f1fae7e) updated only the roadmap and verification history. The prototype remains private.
- [ ] Before further publication, check the complete outgoing changes, author metadata and approved wording. [RM-014](#rm-014-prepare-a-supported-distribution) tracks unresolved asset rights.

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
- [ ] **Companion proposal.** After [RM-031](#rm-031-prototype-native-playback-events) and [RM-020](#rm-020-establish-what-adb-and-a-device-companion-can-observe), evaluate a separate read-only Home Assistant player per paired device without permanent ADB. Preserve existing control targets. Compare freshness, setup effort, resource use and viewing-data retention before choosing a transport.
  Other-app metadata, connection and permission health, progress, diagnostics, controls and automation signals tied to confirmed playback remain candidates requiring separate approval.

---

## ✅ Completed checkpoints

### RM-017: Render research notification fields as literal text

- [x] **Locally verified — 12 October 2026.** Both notification generators render provider fields literally; 20 existing template/sequence tests, 24 rendered report cases, local Chrome checks and independent review passed.
  No injected links/images or browser requests; saved HA scripts remain unchanged and need regeneration before reuse. [Fix evidence and installed-HA limits](VERIFICATION.md#literal-research-notification-fields--12-october-2026).

### RM-016: Correct stale metadata across app changes

- [x] **Locally verified — 12 October 2026.** Corrected empty-gap provenance and independent artwork freshness; historical claims were reconciled.
  26 model and 30 browser checks plus independent model review passed; source is committed as `4c1bab6`. Installed HA acceptance remains under RM-011/RM-013. [Fix evidence](VERIFICATION.md#stale-metadata-correction--12-october-2026).
  The later [item-change regression](#rm-025-prevent-old-programme-details-after-an-item-change) was fixed and passed a separate installed transition check.

### RM-006: Decide on the banner-observer prototype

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

### RM-002: Install and mount the card in Home Assistant

- [x] **Completed — 11 October 2026.** Owner confirmed registration and live idle/Plex/TiviMate rendering; TiviMate pause/resume worked.
  Broader device/app acceptance remains open. [Live evidence](VERIFICATION.md#owner-assisted-live-checks--11-october-2026-in-progress).

### RM-001: Implement the approved compact multi-room card locally

- [x] **Completed locally — 7 October 2026.** Featured room, active-room previews, honest fallbacks and supported controls passed initial automated/browser checks.
  Local sample evidence only. [Details](VERIFICATION.md#passed).

---

## 🗂️ Supporting records

[Verification and historical trial results](VERIFICATION.md) · [Approved design](DESIGN-DECISIONS.md) · [Current setup](README.md) · [Research scripts and finite-trial instructions](scripts/research/README.md) · [Asset notices](assets/NOTICE.md).

Research references: [Android sandbox](https://source.android.com/docs/security/app-sandbox), [media-session access](https://developer.android.com/reference/android/media/session/MediaSessionManager), [metadata callbacks](https://developer.android.com/reference/android/media/session/MediaController.Callback), [accessibility observations](https://developer.android.com/reference/android/accessibilityservice/AccessibilityService), [restricted settings](https://support.google.com/android/answer/12623953), [background-service restrictions](https://developer.android.com/develop/background-work/services/fgs/restrictions-bg-start).

Historical local checks missed RM-016/RM-017 and never established live acceptance. Detailed counts, timing uncertainties and failed/limited attempts remain in VERIFICATION.md and the audit. Keep dates, evidence, blockers and next actions current after authorised work; roadmap updates grant no implementation or publication authority. Stream proxying/transcoding, VPN features and unrelated device changes remain out of scope.
