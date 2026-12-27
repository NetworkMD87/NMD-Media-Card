# Verification history

## Companion hardening — 27 December 2026

- **Local model.** 449 assertions passed. Reproduced and fixed older playback events getting through after an undated update and stale positions returning after an item change. Generic simulated Plex, Silo and Emby cases covered movies, episodes, partial fields and late events. No real app compatibility is implied.
- **Disposable Android TV API 29.** Reproduced loss of metadata when a session started before its first playback state. The corrected build retained observed fields through startup. Preview and cancellation, stop and resume, artwork fallback, 20 rapid metadata changes and 20 session replacements reached the expected final states. Some intermediate updates were skipped. Guide metadata alone cannot confirm playback.
- **Recovery.** Revocation, process exit, regrant and player restart passed. A sleep test stalled on a guest power query and required a restart. A shorter test verified asleep, awake and subsequent playback changes. A cold boot returned an empty observation before a new session appeared. Temporary access, apps and the disposable emulator were removed.
- **One instrumented emulator run.** Quiet playback used 1 ms of process CPU over 20 seconds. Separate workload samples ranged from 5.4 to 7.8 MiB of proportional memory. 201 playback callbacks caused no metadata reads or image comparisons. Batching reduced 30 duplicate artwork callbacks to four reads, with no new image candidate. A changing batch converged on the final image. These measurements include test overhead and do not predict physical performance.
- **Scope.** The updated observer accepts only a synthetic fixture. The physical trials below used an earlier separate build. Sustained sleep, guide tuning and ordinary setup still need [physical qualification](ROADMAP.md#rm-020-establish-what-adb-and-a-device-companion-can-observe). [Home Assistant delivery](ROADMAP.md#rm-015-decide-on-optional-product-improvements) remains a proposal.

## Companion channel switch — 27 December 2026

- **Physical test, Android API 30 and TiviMate 6.0.0.** The owner confirmed a channel switch and return. The companion used one session subscription throughout.
- Channel and title change counts each rose from zero to one and then two. The artwork count rose from one to three including the initial image. Seven metadata and six playback callbacks arrived. No active-list changes or missing title/channel samples were counted. These counters cannot verify exact return identity, artwork correctness, latency or cancelled tuning.
- The final report showed playing. Listener revocation was verified before uninstall. Package and grant absence, foreground player and active audio were checked afterwards. ADB was disconnected. No remote input or playback commands were sent. [Remaining qualification](ROADMAP.md#rm-020-establish-what-adb-and-a-device-companion-can-observe).

## Passive companion trial — 27 December 2026

- **Physical Android TV, API 30, TiviMate 6.0.0.** A separate local build limited to this app passed 390 model assertions and signature and alignment checks. Temporary ADB-assisted listener access exposed one playing session with programme and channel candidates, embedded artwork, duration and position. The report used field presence, playback state, elapsed time and counters.
- **15 minutes of unchanged playback, confirmed by the owner.** One subscription and one artwork candidate. No active-list, metadata or playback callbacks after the initial read. This did not exercise a programme boundary. Two proportional memory samples were approximately 7.0 and 8.6 MiB. They establish neither a trend nor CPU or battery cost.
- **Cleanup.** Foreground player and active audio were present at setup and after removal. No input or playback commands were sent. Listener revocation was verified before uninstall, then package and grant absence were checked. The temporary connection was closed. Further testing requires separate approval under [RM-020](ROADMAP.md#rm-020-establish-what-adb-and-a-device-companion-can-observe).

## Companion prototype — 27 December 2026

- **Local automation.** 390 Java assertions passed, including separate room models, rapid session and programme changes, delayed callbacks, missing fields, duplicate artwork and position-only updates. Review identified a lost metadata update before resume and a dropped seek with an equal timestamp. The pre-resume regression failed before repair. Both cases now pass. Generic synthetic Silo, Plex and Emby examples make no channel inference.
- **Disposable Android TV API 29.** Both local APKs passed signature and alignment checks and requested no manifest permissions. Android blocked the synthetic background service until it received a temporary fixture-only exemption. The observer used a separate ADB-assisted notification listener grant. It read an already active session, then received pause, resume, buffering, seek, partial metadata, programme change, stop, replacement, ambiguity, return to one session and destruction. Duplicate metadata and playback updates left the artwork count unchanged. The ordinary dump was idle.
- **Recovery.** Revocation removed the grant and report. Reconnecting after a fixture change showed the replacement paused without old artwork. Final revocation, package removal, emulator shutdown and disposable profile removal were verified.
- **Emulator scope.** This build accepted only the synthetic fixture and used callbacks without polling. Android can advance a playing position on read. Neither timing nor metadata proves successful tuning. The separate physical trials above used a different build. Ordinary setup, sustained resource use, Home Assistant delivery and controls remain open under [RM-031](ROADMAP.md#rm-031-prototype-native-playback-events) and [RM-020](ROADMAP.md#rm-020-establish-what-adb-and-a-device-companion-can-observe).

## Installed Plex artwork — 27 December 2026

After cancelling the temporary ADB preview, the owner supplied two Plex dashboard screenshots. Both show Playing, the Plex logo, a pause button and distinct titles and elapsed/total times, without visible background artwork. Still images cannot establish progress advancement or successful controls. The card reads the configured player's entity_picture, filters unsafe or stale values and hides images until loaded. Compare field presence without recording private URLs. Neither the missing image source nor a regression is established.

## Card performance and assets — 27 December 2026

**Local only.** Two synthetic players in headless Chromium, one playing and one paused. A temporary counter at the entrance to `buildDevice` measured repeated work after 100 warmup updates. The same test changed a light 1,000 times, called the progress method 100 times and changed one room's position 100 times. No additional full renders occurred in either run.

| Browser workload | Original model builds | Optimised model builds |
| --- | ---: | ---: |
| 1,000 unrelated updates | 3,000 | 0 |
| 100 progress ticks | 100 | 0 |
| 100 single-room changes | 300 | 100 |

The unrelated batch took 24.7 ms before and 2.1 ms after in sample runs. Tick and single-room batches were too short for a speed claim. These are synthetic timings, not installed HA latency, energy or CPU measurements.

The original passed 36 browser checks. Three additional checks initially failed on unnecessary updates, static timers and visibility. Independent review exposed a fourth failure where a tick could read an in-place item change ahead of validation. The fix advances only captured timing. Final checks passed 34 Node model tests, 11 offline Silo tests and [42 browser checks](tests/browser.html) against the extracted candidate without instrumentation. Coverage includes offscreen return, Silo component changes, pending controls and reconnect.

All 14 files in the local test package matched source. Size fell from 215,852 to 90,749 bytes versus the 19 December package. The [asset notice](assets/NOTICE.md) describes third-party restrictions. The smaller icon files remain local.

Compared both packages at 320 and 455 CSS pixels with four app icons and 1× through 4× display density. Rejected a recompressed TiviMate candidate after a colour shift. The final Chromium captures matched exactly at 2×, 3× and 4×. At 1× a few colour channels varied by one level between captures without visible layout change. Installed HA, other rendering engines and real-device responsiveness remain unverified.

## TiviMate session and player routing — 27 December 2026

- During owner-confirmed viewing, two passive samples on the verified Shield showed TiviMate 6.0.0 in the foreground, active audio and a playing session at normal speed. Both descriptions included a programme and channel. Android reported ten metadata entries without listing their keys. This supersedes the earlier assumption that the 5.3.3 observation applies to current versions. It establishes neither when support changed nor whether the information stays current through tuning.
- The owner's Home Assistant template showed the ADB player playing with the correct package and no title. The configured master was off with no active child. The existing card reflected that state. An unsaved preview using the ADB player showed playback and the app icon without programme or progress. No control was exercised. This isolates the mismatch for this sample. The cause of intermittent failures in other apps remains open.
- The [MediaSession2MQTT 1.1.6 converter](https://github.com/cbeyls/MediaSession2MQTT/blob/1.1.6/app/src/main/java/be/digitalia/mediasession2mqtt/mqttmediaplayer/PlayerConverters.kt) emits one title and a duration. Its [worker](https://github.com/cbeyls/MediaSession2MQTT/blob/1.1.6/app/src/main/java/be/digitalia/mediasession2mqtt/MainWorker.kt) publishes five sensors without a separate channel or playback commands. This was source review only. No broker or third-party app was installed.

## Diagnostic APK — 27 December 2026

- The local diagnostic passed 29 Java checks. Its test signature and alignment verified. The compiled manifest exposed only the protected listener and requested no permissions. Notification access required a separate grant.
- 29 Java checks passed, including action masks, unknown states, unsafe text, Unicode line separators, concealed identifiers and unknown keys. An independent review prompted the separator tests.
- Disposable API 34 Android TV emulator with ADB-granted listener access. A temporary synthetic app used the expected package name to exercise the real filter. Its ten entries produced separate title and subtitle, duration, year and description. The report hid URI and ID values, a URL in the title and a custom key. State was playing and the action mask was 519. No control was sent.
- The emulator lost its activity service during follow-up. Crash logs showed System UI failing to inflate a volume drawable. After Android recovered, the synthetic report passed again. A plain dump showed only idle, a different supported package had no match, and an unsupported target was rejected. Stopping the fixture yielded no matching session. Revoking access removed the bound service. The temporary AVD and fixture were removed and task helpers exited.
- The emulator used synthetic values. The subsequent physical test is recorded separately below.

## Physical TiviMate diagnostic — 27 December 2026

- On the identity-verified Shield (API 30), TiviMate 6.0.0 was foreground with active audio before installation, after installation, after the report and after removal. The diagnostic was initially absent and had no grant. One background installation and temporary ADB-assisted notification grant yielded a single matching session. No launch, remote input, playback command or dashboard change was made. Access was verified absent before uninstall and both package and grant were verified absent afterwards.
- All ten keys were enumerated. TITLE and DISPLAY_TITLE matched the programme in the earlier passive summary. ARTIST and DISPLAY_SUBTITLE matched its channel. DURATION was positive. ALBUM_ART, ALBUM_ART_URI, ART_URI, DISPLAY_ICON and DISPLAY_ICON_URI keys were present with values withheld. No artwork was fetched or validated.
- The session reported playing at normal speed and a position within the reported duration. The action mask (519) advertised stop, pause, play and play/pause. No controls were tested. This sample does not establish live progress accuracy, transition freshness, artwork usability, installation without ADB, callback delivery or Home Assistant integration. [Remaining checks](ROADMAP.md#rm-020-establish-what-adb-and-a-device-companion-can-observe).

## Physical artwork sample — 27 December 2026

- Diagnostic 0.2 passed 35 Java checks, synthetic artwork formatting and reference concealment, signature verification and alignment. Notification access was granted separately.
- One playing TiviMate 6.0.0 session on the verified Shield. ALBUM_ART and DISPLAY_ICON produced identical 320 × 192 PNGs (14,812 bytes each). Visual inspection confirmed a channel logo. ALBUM_ART_URI, ART_URI and DISPLAY_ICON_URI held the same HTTPS reference. Its contents were neither disclosed nor fetched. No separate embedded programme artwork was found in this sample. Other channels, changes during tuning and redistribution rights remain unverified.
- Foreground and active audio checks passed before installation, after installation and after removal. No launch or playback commands. The temporary grant was verified absent before uninstall and the package and grant were both absent afterwards. No permanent helper or Home Assistant change.

## Silo title-only detail — 13 October 2026

- A paused Silo sample displayed its title and progress without artwork. The screenshot did not establish the source of the missing image or whether the controls worked.
- Silo with a current title now omits the generic `Programme information unavailable` line when no real details exist. The existing renderer omits null details. Real details, missing-title/stale-data fallbacks, artwork and playback data remain unchanged.
- Focused model checks: `node --test tests/media-model.test.js` passed **27/27**, including playing/paused Silo, actual details, absent titles, other-app fallback and stale app transitions. The first regression run failed because the test passed previous state outside the options object; corrected the test invocation and reran.
- `git diff --check` passed. No browser or installed HA check was run for this change; deployment and owner acceptance remain outstanding.

First local implementation of the approved featured-room design. The 7 October results below cover local verification only; the later live-test section records separate, bounded evidence.

## Passed

- `node --test tests/media-model.test.js`: **18/18**.
- Native browser checks at `/tests/browser.html`: **21/21** in isolated Chrome through Playwright CLI. Rerun after model fixes and use of the real `type: custom:nmd-media-card` configuration shape: **21/21**.
- Browser scenarios: idle/off/unknown/unavailable; app-only and assumed playback; feature-gated service targets; room switching and selection retention; 3 active devices; image errors; literal untrusted titles; service failures and duplicate requests; focus during pending controls; reconfiguration with an old request in flight; disconnect/reconnect timer cleanup.
- Browser overflow/touch-target checks at card widths 320, 400, 455 and 520 px, including long titles and room names.
- Visual review: 455px card on desktop in dark theme and 320px card in a 390px browser viewport with light theme. The featured artwork stays dark for readability in both themes.
- `node --check` for card, styles and local preview server; no trailing-whitespace matches in source/tests/demo/scripts/documentation.
- Independent reviewer: no unresolved findings after corrections. Review independently reran the 18 model tests; browser evidence was collected by the primary agent.

## Findings corrected

- Accept HA's `type` and standard card layout/visibility fields.
- Never render programme metadata from a mere `on` state.
- Retain app provenance through idle/off/missing-entity gaps so unchanged previous-app metadata remains suppressed. This historical scoped result was incomplete: the 11 October audit found empty gaps before a switch and artwork-only refreshes were not covered. See the [12 October correction](#stale-metadata-correction--12-october-2026).
- Prevent inherited object properties from being mistaken for app logo URLs.
- Keep the playback control keyboard-focusable during pending requests while rejecting duplicate actions.
- Do not show failures from a request made under an obsolete card configuration.

## Failed or limited attempts retained

The initial sandboxed browser launch failed in Chrome's crash reporter. Running the browser outside that sandbox then timed out against the sandboxed loopback server. Both were moved to the host's loopback environment, with scoped execution approval, and the browser checks passed. No protection settings were disabled and no HA/device connections were made.

At the original 7 October checkpoint no Git repository existed. The earlier claim that a Git diff check passed was unsupported.

## Source hashes for the final checks

SHA-256:

```text
src/card.js                 24891D3941E347B54D3440DB1758AE605B9D04FC8722DC78B54EA72CBE849AA9
src/media-model.js          DF2B4C1EA57381FF4C8C0701990C6EEB0D07507A6070C1F73FE171B91295C38A
src/styles.js              D8AC4DC3E9D2F40A7516A246DDDA2B6C1E3DBBF6CE4A8979CEE606EF5634ECD5
tests/media-model.test.js  C2EB2F8EC746FAB54D328F2D22E16E8802F39AEC84A8F32E03857F7ED996BA1E
tests/browser.html         05235DA6E479AA03816B4770DC343E681A7E427119C773BDEBFA70F2823257A3
```

## Still unverified as of 7 October

Real HA mounting/theme behavior, real entity and universal-player routing, metadata freshness supplied by integrations, artwork quality, supported controls on either physical Shield, Silo session compatibility, TiviMate channel identity and phone/tablet physical touch interaction. No licence, minimum HA version, distribution or release acceptance is implied.

## Owner-assisted live checks — 11 October 2026 (in progress)

- Owner screenshots confirmed the desktop idle view and Plex playback with artwork, duration and position. TiviMate playback appeared off on the configured player. Android TV Remote showed an assumed state and no useful app fields.
- Device checks on TiviMate 5.3.3 showed the foreground package and audio changes on pause, but no matching media session. A residual unrelated session had no useful state. This differs from the [later sample](#physical-tivimate-diagnostic--27-december-2026).
- After ADB integration setup the test card showed the app, playing state, screen capture and pause button. Channel and programme details were still missing.
- Read-only inspection found no advertised channel/programme interface in TiviMate's registered components. This does not rule out undocumented mechanisms. An initial UI hierarchy had 31 nodes with no text or descriptions. While the owner repeatedly opened the programme banner, four samples had 55 nodes and exposed a playlist-group label, time and programme-title text. After the banner closed, the follow-up sample again exposed no text. This supports further UI-metadata investigation, not automatic channel identity or a reliable integration. Temporary device XML files were removed; no private application data was read.

## Requested local card update — 11 October 2026

- Added the genuine TiviMate Google Play icon for the owner's local test, with separate provenance and a redistribution-rights limitation in the asset notice.
- Removed repeated app-name programme headings and duplicate app names in room previews. Real programme titles remain visible, including a title identical to the application name. Text remains available if a corner logo fails to load.
- `node --test tests/media-model.test.js`: 19/19 passed, including title-provenance regression coverage.
- Existing browser harness: 24/24 passed, including local TiviMate icon loading, heading omission, genuine-title preservation and preview text. Existing controls, stale-metadata, accessibility and container-width checks passed. Browser console contained only an expected missing preview favicon (404).
- The local visual check covered 320 and 455 px. All ten test package files matched source.
- The owner confirmed extraction of all ten files. The first refresh still showed the previous label and duplicate heading. Browser caching was suspected. See the fresh-folder check below.
- Following the fresh-folder/resource change, the next owner screenshot shows the corner icon and no duplicate heading. The owner requested replacing that Google Play icon with TiviMate's blue website symbol and rounded corners; the first icon choice was not accepted.

## Official logo revision — 11 October 2026

- Replaced TiviMate's local PNG with the owner's selected official website symbol, unchanged on disk, and applied 4px corner rounding in the card's CSS.
- Added Silo's unmodified official square project icon and supplied brand notice. The official guide identifies this asset for compact integration placements. The existing Emby logo remains included.
- Final browser harness: 25/25 passed, including Silo image loading, accessible app name and text fallback. All three requested logos loaded at 24 × 24px in the local sample preview; computed TiviMate corner radius was 4px. No playback/model changes were made for this revision.
- All three logos rendered locally. All twelve files in a fresh test package matched source and the owner confirmed extraction. The installed card showed the revised icon, playback state and a screen capture without a duplicate heading. The owner reported successful TiviMate pause and resume. Other apps and devices remained unverified.

## Passive TiviMate metadata check — 11 October 2026

- Reverified the test Shield identity and TiviMate foreground process without sending input or changing playback.
- Read a bounded, current-TiviMate-process diagnostic-log sample (450 retained lines). There were no matches for programme/title, channel-name, EPG, metadata, now-playing or current-channel keywords. Raw logs were not saved. This rules out a useful metadata match in this sample, not all possible logging or undocumented interfaces.
- At this stage, evidence was limited to programme text exposed while the short information banner was visible. No automatic channel identity or full metadata feed had been established. A background helper remained a proposal, not implemented work.

## Visible TiviMate guide and description check — 11 October 2026

- The guide and programme description panel exposed the selected title, time range, description and channel labels. These fields describe the selection and cannot prove current playback.
- This proves that these visible views expose useful text. It does not establish that guide selection always matches the playing channel, that text remains available with the guide closed, or that an automatic background collection method works. The subsequent two-channel comparison is recorded below. Temporary device XML files were removed; no private application data was read. No channel-switch, recording or playback-control command was sent in this check.

## Channel association, banner freshness and logos — 11 October 2026

- On the verified test device, a guide focus change updated details while leaving the playing marker unchanged. The playback banner showed channel, current and next programme details, time range and remaining minutes. Once closed, its 31-node hierarchy exposed no text. Direct tuning triggered a new banner.
- Visible logo nodes supplied no usable image source. Temporary captures were removed. This evidence is limited to the tested layout.

## Xtream metadata probe preparation — 11 October 2026

- A bounded read-only catalogue request initially failed to reach the service. After configuration correction it returned one unique candidate and two ambiguous variants for another lookup. Matching by name alone was insufficient.
- A single image request returned a PNG verified in a local preview. The bounded guide query returned four entries. Decoding produced readable titles and schedules. Catalogue and guide availability do not establish current playback, reliable channel mapping or redistribution rights.
- The [research scripts](scripts/research/README.md) limit request and response scope. Provider data, private addresses, credentials and images are excluded.

## Follow-up architecture investigation — 11 October 2026

- A separate, read-only Astra investigation reverified the test Shield and TiviMate foreground state. Additional passive TV-input and TiviMate-filtered notification snapshots yielded no TiviMate TV-input reference or matching notification records. This is bounded negative evidence, not proof that no interface exists. No files, installations, settings, playback controls or provider requests were changed by that investigation.
- No continuously available current-channel signal was established. Astra recommends evaluating a separate, event-driven accessibility helper for naturally appearing playback banners instead of permanent ADB hierarchy polling. Android supports UI-event callbacks and window-content retrieval ([primary API documentation](https://developer.android.com/reference/android/accessibilityservice/AccessibilityService)); sufficient TiviMate events, capture reliability, device overhead and interaction with other accessibility services remain untested.
- Retaining a banner observation does not prove it remains current: an unchanged channel and an unobserved channel change can both leave an empty hierarchy. The prototype must distinguish last-observed information from confirmed-current information, reject guide-focus metadata, start unknown after observation gaps, handle app exit/sleep and keep devices separate. Provider schedules must not be presented as paused or time-shifted playback position.
- The owner favours downloading a channel logo when first needed and retaining it locally, avoiding downloads for unwatched channels. Catalogue/image refresh and banner retention were discussed; no cache or helper has been implemented. Helper installation/accessibility permission, channel-logo placement and a physical validation plan remain decisions for the next phase.
- Preserved the four credential-free research snippets and their mocked-network checks under [scripts/research](scripts/research/README.md). Private responses, downloaded provider images, screenshots and installation archives remain outside version control.
- Checkpoint validation: 19/19 media-model tests and all 29 offline research checks passed. Research checks mocked every network request; no provider or device was contacted. The earlier 25/25 browser result covers the unchanged card source and was not repeated for this documentation/script-preservation checkpoint. `git diff --check` passed.

The [project roadmap](ROADMAP.md) tracks outstanding outcomes and decisions. The accessibility-observer recommendation above was a proposal; the subsequent owner decision and ADB-first trial are recorded below.

## ADB-first capture trial — 11 October 2026

- The owner approved evaluating the existing ADB route before adding a Shield helper app, with manageable setup for other Home Assistant users. The proposed sequence at that point was banner capture, retained last-observed channel, then cached provider logos/guide data if reliability permits. No new card presentation, accessibility permission, release or Git/GitHub mutation was approved.
- Added a finite, input-free diagnostic under [scripts/research](scripts/research/README.md#finite-adb-capture-diagnostic). It checks awake/TiviMate context before and after capture, bounds the UI dump, removes its unique temporary file, and emits only a fresh sample marker, status, timing and node/text counts. It never emits raw screen text or provider credentials. The HA action targets one explicit ADB media-player entity; it needs no new API token or device app. This is a diagnostic, not an installed collector or supported setup package.
- Physical tests on TiviMate 5.3.3 found no readable programme fields with the banner closed. Short-lived visible banners supplied text. These samples do not establish HA latency or an unattended success rate.
- Nine offline diagnostic checks passed, covering YAML command round-trip, target validation, serial mismatch, malformed/inconsistent responses, fresh markers, context changes, timeouts and bounded sample count. They mocked ADB calls and made no network/device requests. An independent Sol reviewer reran all nine checks and found no actionable issue; HA freshness still requires comparing the new reply's marker against any previously retained `adb_response`. Existing card/model/provider code was unchanged, so its earlier tests were not repeated. A prepared, ignored YAML action targets the owner's supplied test room ADB media player.
- Two owner-run HA actions returned distinct markers. The closed banner yielded 31 nodes without text in 2,120 ms. The visible banner yielded 55 nodes in 2,100 ms. No persistent automation was enabled.

## Finite automatic HA trial preparation — 11 October 2026

- A [script generator](scripts/research/ha_adb_capture_trial.py) prepared a short count-only capture trial. This step used offline tests only.
- The script is manually started with `mode: single`, no triggers, eight sequential calls to the unchanged count-only capture command, and one-second gaps. At the measured single-action timing, a normal run is expected to take about 25 seconds. It starts no new capture once 30 seconds have elapsed, but this does not cancel an in-flight remote/HA action or establish a hard runtime deadline. Capture errors, changed/asleep/non-TiviMate context, malformed responses and stale markers stop the trial without retries. A local persistent notification reports counts, attempt start offsets, device diagnostic time and HA action duration; no screen text, channel names or provider data are reported.
- Each attempt resets its response variable and consumes the returned service response rather than treating a retained entity attribute as a new observation. It rejects the previous valid marker and repeated markers in the run, checks response shape/status/count consistency, and keeps observations separate from channel identification. `stop` exits the whole script; there is no permanent collector or new card behavior.
- `python -B scripts/research/test-ha-adb-capture-trial.py`: 8/8 passed with Jinja2 template evaluation and mocked services/clock. Covered closed/visible/closed samples, prior/repeated markers, all non-ok statuses, missing/malformed/wrong-room/inconsistent responses, service failure, elapsed-time gate, finite sequential configuration and target validation. The original nine diagnostic checks also passed. An independent Sol reviewer reran all 17 and found no actionable issue. These are offline checks, not native HA schema/runtime or physical automatic-capture acceptance.
- Template dependencies were confined to the local test environment.
- The trial tested detection of visible text. It could not establish reliable channel attribution.

## First automatic HA trial — 11 October 2026

- The owner reported seven fresh captures in 33.4 seconds. The time limit prevented an eighth. Only one natural banner was detected across two channel changes. HA actions took 2.996–5.092 seconds. Missed changes remained an open risk.

## Controlled automatic HA repeat — 11 October 2026

- Two deliberate banner openings produced two readable captures in eight fresh attempts over 28.5 seconds. HA actions took 2.092–3.000 seconds. This controlled result does not establish reliable detection during normal tuning.

## Actual playback-banner fields — 11 October 2026

- A bounded direct tuning trial captured the expected current and next programme fields on the initial, alternate and restored channels.
- All seven fields were present exactly once beneath the same TiviMate banner container, `ar.tvplayer.tv:id/49p`, in baseline, adjacent and restored samples. Resource IDs are observations from this version; stability across app versions, layouts, missing guide data or other screens is unverified.

| Banner field | Resource ID suffix |
| --- | --- |
| Channel name | `b7` |
| Current title | `152` |
| Current schedule | `315` |
| Remaining minutes | `3lj` |
| Current description | `m2` |
| Next schedule | `9v` |
| Next title | `37v` |

- A task-private Windows wrapper initially decoded UTF-8 ADB output using the default CP1252 encoding, producing garbled accented characters and punctuation. Verified a strict, reversible CP1252/UTF-8 round-trip against the retained XML and corrected the private wrapper to decode UTF-8 explicitly. Offline checks passed for the seven unique, nonempty fields inside the container in all three samples, restored channel identity, programme title and accented/punctuation text. No further device input was required.
- This completes the bounded physical field inspection. The actual fields were read through laptop ADB, while the owner's earlier HA runs transported only counts. No reusable parser, HA field service response, persistent collector, guide classifier, cache or card change was implemented. The container is a useful classification candidate, not proof that guide focus can always be rejected. Earlier possible missed-banner evidence remains open; unattended switch reliability is not established.
- Final passive checks reverified the serial and found no remaining task capture files or UI-dump processes. Shared ADB was left running. No screenshot, provider request, installation, setting change, persistent automation or Git/GitHub mutation occurred. Only private inspection artifacts and evidence/roadmap documentation changed in this step; document diff and link checks passed. Existing card tests were not repeated because card code was unchanged. [RM-007](ROADMAP.md#rm-007-build-and-qualify-the-banner-observer) remains open, next checking actual field transport through HA and guide-focus rejection.

## HA channel and guide check preparation — 11 October 2026

- The owner approved checking actual fields through HA and preventing guide browsing from being mistaken for playback, with brief TV interruptions. No callable HA service connection was available in this session. Prepared a one-shot, manually run HA script for the already supplied test room ADB media player; actual HA execution/field response remains awaiting the owner. No new API token, helper app, Python installation in HA or persistent collector is required.
- The foreground and target were verified. A guide-return sequence took longer than intended and unexpectedly changed playback. Do not automate guide navigation during viewing.
- Added the research-only AWK filter, capture wrapper and [HA script generator](scripts/research/ha_adb_channel_check.py). The filter accepts seven unique TextView fields only beneath one package-owned playback-banner ViewGroup; observed guide markers block attribution and return no fields. Unknown/malformed layouts, foreign-package banner contents, unsupported versions, unsafe text and missing/duplicate fields accept no channel. The command checks awake/foreground context before and after capture, bounds its dump and removes its unique temporary file. It sends no input, wake, tuning or settings commands.
- The HA script makes exactly one capture, resets its response, consumes the explicit target's action response, validates the JSON protocol/types/field keys and rejects the preceding marker. JSON decoding occurs within one template to avoid HA converting a JSON-looking intermediate result to a native dictionary before decoding. Error/stale/guide replies cannot populate the notification with channel/programme text. Banner/guide notifications remain separate for comparison; no card/channel-state update or metadata retention is implemented. Actual banner values may be stored/logged by HA, as described in the [official action reference](https://www.home-assistant.io/actions/androidtv.adb_command/); raw XML and arbitrary guide/playlist labels are not emitted.
- Local checks passed against eight newly saved, ignored device hierarchies: two banners returned exactly seven fields equal to an independent ElementTree extraction, four guide captures returned zero fields, and two closed-playback captures returned zero fields. Android's own AWK separately processed saved banner/guide/closed XML with the same results and preserved UTF-8 schedule/title values. These Android parser checks replayed captured input; they were not live HA service calls. One fresh input-free command on the Shield returned `no_banner`, no fields, reported 2,069 ms through its post-capture context check. No remote input was sent during parser compatibility checks.
- Seventeen synthetic parser/source checks and nine offline HA template/service checks passed. An independent Sol reviewer reran the nine HA checks and found no additional actionable issue; their Git MSYS parser/syntax execution was blocked by sandbox startup errors. Primary/worker parser and assembled-shell syntax checks passed outside that restriction. These checks do not run native HA or qualify all physical guide layouts. The owner-specific YAML was decoded with PyYAML and compared with the complete generated mapping, including shell/template text.
- The initial parser lacked a tested numeric-whitespace entity path and could retain banner scope after a self-closing banner; corrected both and added regressions before preparing the final owner artifact. Tightened the exact-version/foreground guards, required field node types/text attributes, and stop before capture if a fresh UUID cannot be generated. The prototype deliberately accepts only the observed uiautomator markup; unknown numeric entities/layouts fail closed. Each field is capped at 512 characters in this research filter. Resource overhead, ordinary/rapid/guide tuning capture rate, observation gaps and version/layout compatibility remain open.
- Existing card/model/provider code and dependencies were unchanged, so their earlier tests were not repeated. No provider request, install, setting change, Git/GitHub mutation or permanent automation occurred. Final passive checks found no task capture files or UI-dump processes; shared ADB was left running. Document diff and local link/anchor checks passed.

## HA channel-check save repair — 11 October 2026

- Owner screenshot reports `Message malformed: template value should be a string at 'sequence[1].data'` when saving the prepared script. No successful HA execution or field result is established by this attempt.
- Reproduced a Jinja compile error in the generated shell command: its JSON `printf` contains literal `{%s}`, recognised as a template tag (`Encountered unknown tag 's'`). HA recursively validates strings in action data, as shown by its [configuration validator](https://github.com/home-assistant/core/blob/dev/homeassistant/helpers/config_validation.py). The earlier mocked service checks did not compile the command data and missed this defect; the data mapping itself was valid YAML.
- Wrapped only the generated action command in a Jinja raw block. Rendering now produces exactly the original, unchanged shell command. Extended the offline checks to compile every generated template before mocked execution and added a regression reproducing the unprotected command error, then confirming protected compilation and exact command preservation. All ten HA checks passed. Regenerated the owner YAML and verified its complete PyYAML round-trip; `git diff --check` passed.
- No TV input, ADB/HA/provider call, parser/device change, dependency change or Git/GitHub mutation occurred in this repair. Actual HA save/runtime acceptance and positive banner/negative guide results remain awaiting the owner; the existing device parser evidence was not repeated for this template-only change. [RM-007](ROADMAP.md#rm-007-build-and-qualify-the-banner-observer) remains open.
- The owner supplied a second screenshot with the same save rejection. Inspection of the exact formerly linked YAML found its command still unprotected, while the generator returned the protected command. The artifact did not match the current generated mapping. This confirms an artifact/source mismatch; the mechanism that left the old file in place is not established, and the second rejection does not prove HA rejected the raw-protected command.
- The revised generated file was re-read, compared with its generator and checked for template compilation and unchanged command output.
- The owner subsequently confirmed that R2 saved successfully in HA. This establishes owner-assisted save acceptance, not execution, field transport or guide rejection. Next is one playback-banner capture on the current channel; guide browsing follows once that result is checked. This follow-up changed only evidence/roadmap documentation; no TV input, live requests or Git/GitHub mutation occurred, and `git diff --check` passed.

## First HA channel-field capture — 11 October 2026

- A one-shot owner test with the banner visible returned all seven readable fields. The device check took 2,120 ms and the HA action took 2,325 ms.
- This establishes one-shot field transport. The script did not update persistent playback state. See the guide checks below and [RM-007](ROADMAP.md#rm-007-build-and-qualify-the-banner-observer) for reliability limits.
- This follow-up changed only evidence and roadmap documentation. No assistant TV input, live service/provider request or Git/GitHub mutation occurred. Documentation diff checks passed; unchanged source tests were not repeated.

## Owner HA guide-browsing checks — 11 October 2026

- Two owner-run guide checks rejected channel attribution. One explicitly recognised the guide.
- Both tested methods accepted no channel attribution. Only the second explicitly classified the guide; the first establishes absence of an accepted playback banner. The exact methods and captured layouts were not supplied, so these results do not prove complete guide-layout classification or identify why the first returned `no_banner`.
- The owner reports that returning from the guide without changing channel does not display a playback banner. Such a return therefore supplies no new banner observation. A previous accepted observation cannot alone confirm that the channel is still current; missed switches and observation gaps remain relevant to any later retention design.
- This completes the requested owner-assisted one-shot banner/guide check. Next is a finite automatic field trial during ordinary tuning to measure actual channel captures, misses and delay. Wider layout/version compatibility and persistent tracking remain unqualified; [RM-007](ROADMAP.md#rm-007-build-and-qualify-the-banner-observer) stays open.
- Only evidence and roadmap documentation changed in this follow-up. No assistant TV input, live service/provider request or Git/GitHub mutation occurred. Documentation diff and changed-anchor checks passed; unchanged source tests were not repeated.

## Finite HA channel trial preparation — 11 October 2026

- The owner approved a short automatic trial of actual channel names with quick tuning and a return to the match. Prepared [ha_adb_channel_trial.py](scripts/research/ha_adb_channel_trial.py), reusing the owner-verified one-shot script's raw-protected ADB action, initial schema/context variables, JSON decoding and response validation. There is no new device command, permanent trigger, helper, provider request or card/channel-state update.
- The manually started script uses `mode: single`, at most eight sequential captures and one-second gaps. It starts no further capture at or after 30 seconds; a running action can finish later. Valid `guide` and `no_banner` rows continue without programme fields. Other statuses or invalid/stale/repeated responses stop with a partial summary. It rejects the valid retained marker and every previously seen marker, including non-adjacent repeats. The summary contains attempt start offsets, sample/status/timings and only accepted banner channel/title/schedule, escaped for display; it does not count samples as switches or claim a continuously current channel.
- The planned test used direct tuning away and back without opening the guide.
- A Luna implementer prepared the two new generator/test files; the primary reviewed them, reused the one-shot sequence components directly and added response-reset, contaminated-guide, malformed-retained-marker and deadline-overrun checks. All ten focused offline template/sequence checks passed with mocked HA services/state/clock, covering names/titles amid closed/guide samples, repeated markers, service/wrong-target/schema/unsafe/context failures, eight-attempt cap, 30-second start threshold and exact raw-protected command rendering. These tests do not execute native HA or qualify physical capture rate. Unchanged parser/card tests were not repeated.
- The generated trial was verified locally before handoff.
- No assistant TV input, live HA/ADB/provider call, dependency change, persistent service or Git/GitHub mutation occurred. No task process remains running. Document diff and changed-anchor checks passed.

## First finite HA channel trial result — 11 October 2026

- Eight fresh samples over 31.2 seconds produced five closed-banner results, two guide rejections and one accepted banner. The owner used the guide and manually exposed the banner. Actual event times were unknown.
- This differed from the planned no-guide, natural-banner away/return test. Record it as a guide-based/manual-banner trial rather than a failed owner procedure or a passed ordinary-tuning reliability check. Guide tuning that supplies no banner is a material gap for passive banner-only tracking; faster polling cannot recover text that is absent. The next trial used direct tuning. Guide-banner absence versus a brief missed banner still needs separate evidence. No persistent collector/helper/card-state change is justified by this run. [RM-007](ROADMAP.md#rm-007-build-and-qualify-the-banner-observer) remains open.
- Only evidence and roadmap documentation changed after receiving the result. No assistant TV input, live HA/ADB/provider call, source/dependency change or Git/GitHub mutation occurred. Document diff and changed-anchor checks passed; unchanged source tests were not repeated.

## Direct channel-tuning HA trial — 11 October 2026

- Eight fresh samples in 31.5 seconds produced six closed-banner results and two accepted banners in the expected away/return order. Successful captures began 7.9 and 15.6 seconds into the run. These offsets are not event latency measurements.
- Keep this evidence separate from the earlier guide-based/manual-OK run. Guide tuning that supplies no playback banner remains a material gap; rapid switching, startup/reconnection, app exit/sleep, observation gaps, programme boundaries/pause, resource use and wider version/layout compatibility remain open. Next is investigation of reliable guide-tuning playback evidence through the existing ADB route before any persistent collector. [RM-007](ROADMAP.md#rm-007-build-and-qualify-the-banner-observer) remains open; no helper or card-state implementation was approved.
- Only evidence and roadmap documentation changed in this follow-up. No assistant TV input, live HA/ADB/provider call, source/dependency change or Git/GitHub mutation occurred. Documentation diff and changed-anchor checks passed; unchanged source tests were not repeated.

## Plex entity comparison — 11 October 2026

- The ADB player lacked the expected metadata. Switching the test card to a universal player exposed artwork, timing and playback state. The active Cast child also lacked the title. The card reads standard media attributes and cannot infer an absent title. See the [universal player documentation](https://www.home-assistant.io/integrations/universal/).

## Plex title-source availability — 11 October 2026

- No native Plex integration entities were present in the sample. A bounded passive ADB session read found no useful Plex title. Neither observation excludes other sources. See [RM-011](ROADMAP.md#rm-011-finish-plex-silo-and-emby-validation).

## Plex ordinary-user source investigation — 11 October 2026

- Prefer options available to ordinary users. Passive foreground inspection returned 19 Plex nodes and no text or descriptions. This did not establish a usable title source.
- A bounded read-only Luna source investigation and primary-source verification identified a candidate distinct from server-wide session listing: Plex documents authenticated library-item lookup at `GET /library/metadata/{ids}` in its [official API reference](https://developer.plex.tv/pms/), and its [token support article](https://support.plex.tv/articles/204059436-finding-an-authentication-token-x-plex-token/) demonstrates that path. The observed Cast content ID contains a library metadata item reference. These facts support investigating a lookup for that known item; they do not prove the artwork token is suitable, that a shared/managed user's authorization works, or that a later response still represents current playback. Generic `user_token` authorization alone does not establish permission scope.
- Next proposed proof: an explicitly identified server/library/item and deliberately supplied ordinary-user authorization, with credential handling/setup agreed first. Limit the request to metadata retrieval without refresh operations; accept results only while the same app/item/device association remains current. Test with non-admin access before claiming wider accessibility; an admin-only success would be insufficient. No backend, automatic token extraction, permanent polling, helper or card behavior was implemented.
- The owner subsequently declined the proposed separate non-admin account test. That test is on hold; account creation is not required and no credentials were requested or used. Shared-user compatibility remains unknown, rather than failed or proven. The standard admin integration remains a last fallback; this decision does not authorize its setup. Further investigation can use existing HA/ADB access and public documentation, while the current artwork/progress behavior remains available and title sourcing unresolved.
- [RM-011](ROADMAP.md#rm-011-finish-plex-silo-and-emby-validation) remains open. The investigation changed only ignored research tooling and evidence/roadmap documentation. Runtime card code and dependencies are unchanged; no Git/GitHub mutation occurred. Documentation diff and changed-anchor checks passed; unchanged source tests were not repeated.

## Stale metadata correction — 12 October 2026

- Reproduced RM-016's empty-inactive-gap and artwork-only-refresh defects in focused model regressions before changing the implementation. Related checks also reproduced inherited artwork returning with fresh programme fields and suppression persisting after returning to the original app.
- Programme/item and artwork signatures now retain their own last meaningful source per entity. Empty idle/off/unknown/unavailable and missing-entity snapshots cannot overwrite those sources. Metadata first observed or refreshed while inactive retains its source without transferring existing ownership to a different inactive app.
- Artwork-only and progress-only updates cannot restore suppressed programme titles, details or progress. Fresh artwork is accepted independently; fresh programme metadata cannot validate unchanged artwork from another app. Legitimate same-app resume, returning to the original source and room isolation are covered. Existing layout, copy, styling and service-control code are unchanged.
- `node --test tests/media-model.test.js`: **26/26 passed**. Seven added model checks cover the gaps above, repeated empty snapshots, initial inactive data, different-app empty updates and entity isolation. Independent review caught the initial-inactive case during implementation; it was corrected, covered and independently rechecked with no remaining findings.
- Local Chrome harness at `/tests/browser.html`: **30/30 passed**, including five added rendering regressions plus existing controls, focus, lifecycle, image-failure and 320–520px layout checks. The first isolation-test attempt assumed selection returned automatically after a room resumed; corrected its setup to explicitly select that room, preserving existing selection behaviour. Final browser console had no errors or warnings.
- `node --check src/media-model.js` and `git diff --check` passed. This is local synthetic/model/browser evidence; no installed HA update, physical-device transition test, title-source qualification or release acceptance is implied. No live HA/device/provider access, dependency change or Git/GitHub mutation occurred. RM-011/RM-013 retain installed app-transition acceptance. The following section records the subsequent RM-017 checks.
- Closed the isolated browser session and stopped the temporary loopback preview server; verified the identified task-owned process family exited.

## Literal research notification fields — 12 October 2026

- RM-017 was explicitly approved for both generators, with no commit/push. The new offline regression reproduced Markdown images, links and autolinks in the old escaped reports before the implementation changed. This is local parser evidence, not an observed live HA request or credential leak.
- Both `ha_adb_channel_check.py` and `ha_adb_channel_trial.py` now use the same Jinja macro to put each provider field in a `<pre>` block. Ampersands are escaped before angle brackets, so raw/encoded closing tags cannot end the block and entity-looking strings remain literal. Backticks, tildes, blank lines and Jinja-looking values cannot create active syntax. Existing schema, credential-text rejection, sample freshness, capture command, finite-trial bounds and accepted field sets are unchanged.
- `python -B scripts/research/test-ha-adb-channel-check.py`: **10/10 passed**. `python -B scripts/research/test-ha-adb-channel-trial.py`: **10/10 passed**. The focused `test-ha-adb-notification-reports.py` check passed **24 report fixtures** (12 payloads through both full generated sequences), asserting exact field text, zero nested elements and zero links/images or other resource-loading elements. Cases cover normal Unicode/quotes/ampersands, protocol-relative images/links, reference links, bare-domain/email autolinks, multiline/blank-line text, both fence delimiters, raw/encoded tag breakout, template-looking text, CRLF/CR, empty optional fields and the 8,192-character field limit.
- The report check uses test-only **Marked 17.0.5**, `gfm: true`, `breaks: true` and token-by-token parsing, matching the options/path in the [HA Markdown element](https://github.com/home-assistant/frontend/blob/dev/src/components/ha-markdown-element.ts) and [Markdown worker](https://github.com/home-assistant/frontend/blob/dev/src/resources/markdown-worker.ts). Assertions inspect output before HA's XSS sanitizer, so safety does not depend on it stripping injected elements. HA's [persistent notification component](https://github.com/home-assistant/frontend/blob/dev/src/dialogs/notifications/persistent-notification-item.ts) uses that Markdown element with line breaks. This does not test the installed HA frontend version or its sanitizer.
- An isolated local Chrome session checked the same **24/24 fixtures**, exact DOM `textContent` and absence of injected elements; the request log was empty and the console had **zero errors/warnings**. Network interception blocked any attempted page requests; none were attempted. The normal and hostile link/image examples were visually inspected locally. The harness used local Marked output and simple preview styling, not installed HA notification styling. Sandbox Chrome startup failed; the scoped check outside the sandbox succeeded after loading content directly because local file navigation was blocked.
- Independent Sol review found no actionable issue and independently reran the 20 existing tests and 24 rendered fixtures. No card/runtime dependencies, live HA configuration, device/provider state or Git/GitHub state were changed. Previously saved HA scripts retain their old templates and must be regenerated before further notification trials; installed HA acceptance remains unverified.
- `git diff --check` and affected local-link/anchor checks passed. Closed the identified task-owned browser session and verified its daemon/unique Chrome profile had no remaining processes; no preview server was started.

## Plex movie and episode HA field check — 12 October 2026

- Three owner-run checks compared a universal player and its active Cast child during movie and episode playback. Both reported timing and artwork but no usable title or episode fields. The observations apply only to those sessions. [Later installed results](#installed-plex-artwork--27-december-2026) differ.

## Plex raw Cast status check — 12 October 2026

- Two initial identity checks failed before connecting. After verification, direct movie and episode samples both reported playing, duration, position, artwork and a library reference. Both used movie metadata type and lacked recognised title or episode fields. No reliable inference about undocumented fields is possible.
- In the inspected [PyChromecast media source](https://github.com/home-assistant-libs/pychromecast/blob/master/pychromecast/controllers/media.py), metadata type **1** is movie and **2** is TV show; title/series/season/episode properties read their corresponding metadata keys. The raw type/title values therefore explain these HA samples without evidence of a parent dropping data or NMD losing supplied titles. This establishes the raw standard Cast gap for two owner-confirmed samples, not why Plex/native Android published that metadata, all Cast/Android interfaces, continuous delivery or installed-HA library-version compatibility.
- Ordinary-user compatibility remained unknown. See [RM-011](ROADMAP.md#rm-011-finish-plex-silo-and-emby-validation) for the changed evidence and current priorities.
- Both probe processes and their Cast threads exited. No persistent helper or server was started.

## Silo playback source check — 19 October 2026

- An Android session supplied a title. Two Cast observations showed advancing position and a nonempty artwork reference. Owner screenshots confirmed artwork, title and progress on both cards. No control was sent.

## Title and playback polish — 19 October 2026

- Implemented the owner's approved 24px Satoshi Bold title, lighter artwork fade and 48px translucent playback control with a 22px white icon, hover/press feedback and visible keyboard focus. Reduced motion disables the press transform/transition. Genuine titles across apps now omit the generic missing-detail line; actual episode/channel details and stale/missing-title warnings remain. No synopsis or new control actions were added.
- The unmodified 26,728-byte Satoshi Bold WOFF2 was obtained from Fontshare and loaded at document scope so it works within the card's shadow root. The supplied FFL 2.0 allows local self-hosting but restricts redistribution: the binary is locally present and Git-ignored, with licence/provenance and per-user installation instructions retained. Font requests resolve relative to the installed module; no external font service is contacted. Public packaging remains gated under RM-014.
- Local checks: `node --test tests/media-model.test.js` passed 27/27, including current-title fallback coverage across five apps and playing/paused/buffering states. The existing `/tests/browser.html` harness passed 30/30 in Chrome, covering selected-entity actions, duplicate/pending requests, error handling, stale metadata, room isolation, focus retention and 320/400/455/520px overflow checks. The expanded test initially assumed a buffering control; corrected that assertion to match the existing intentional no-control behavior.
- Focused real-browser checks confirmed Satoshi loaded (700, 24px/29px), a 48px control and no detail element on a title-only movie. Blocking the font request retained a visible fallback title; restoring it loaded Satoshi again. Narrow light-theme pause switched to Resume, and reduced motion produced a zero-duration transition. Long-title and white-artwork samples were visually inspected; full titles wrap and may grow beyond two lines at 320px rather than being clipped. A dark outer edge supplements the white focus ring over bright artwork.
- Local screenshots covered movie, paused, bright-background and keyboard-focus states.
- Independent reviewer found no actionable code issues and separately passed the 27 model tests. No HA deployment, Git staging/commit/push, or publication occurred. Installed dashboard and phone/tablet acceptance remain open under RM-013.

## Polish install package — 19 October 2026

- The local test package included the unmodified title font under its separate terms. Owner terminal output showed 14 files extracted into a fresh folder. The owner confirmed the resource switch and reload. The previous installation was retained for rollback.

## Silo pause investigation — 19 October 2026

- Local pointer tests verified button dispatch. Read-only device checks showed an active Silo media session. Local event handling alone could not establish receiver control.
- Current upstream [HA frontend control selection and dispatch](https://github.com/home-assistant/frontend/blob/dev/src/data/media-player.ts) also chooses `media_pause` for a playing entity with pause support and calls the media_player service with the entity ID. The [Universal Media Player implementation](https://github.com/home-assistant/core/blob/dev/homeassistant/components/universal/media_player.py) prefers an explicit command override, otherwise forwards to its active child; with no child it can return without an action. The [Cast implementation](https://github.com/home-assistant/core/blob/dev/homeassistant/components/cast/media_player.py) calls the selected media controller's pause method. These upstream development sources explain candidate routes, not the user's installed versions or configuration.
- The current public [Silo playback service source](https://github.com/Silo-Server/silo-android/blob/main/android-shared/src/androidMain/kotlin/org/siloserver/silo/common/player/SiloPlaybackService.kt) was inspected around session/controller handling. Its documented session rejection concerns an empty cold-start media-button caller; this is not evidence of a restriction during the observed active playback. The installed APK was not matched to a source revision. No verified Silo-specific defect was established.
- The owner observed unchanged playback with the stock and custom cards. The universal player and active Cast child both advertised pause and play. A direct child action reported completion without changing playback. Physical controls worked. Earlier successful TiviMate control used a different integration.

## Silo pause resume point — 19 October 2026

- At this checkpoint the alternative Android control route through Home Assistant was unverified. Before another test, identify the active integration and compare real playback with reported state. See [RM-022](ROADMAP.md#rm-022-diagnose-and-resolve-silo-playback-controls).

## Silo API metadata feasibility — 3 November 2026

- A bounded read-only investigation established that session capabilities advertised playback commands, but no command was sent. A server command can end an unacknowledged session. Command testing requires separate approval.
- An initial administrator request had excessive scope. The revised diagnostic restricted the session selection to the requesting account and matched the relevant profile before checking one catalogue item. The response supplied matching episode and series titles, season and episode numbers, a description and artwork references. Profile mismatches and missing fields require explicit handling.
- A narrower catalogue-only route was subsequently verified in the [scoped-key check](#silo-catalogue-key-check--24-november-2026).

## Right-edge artwork crop preview — 18 November 2026

- Rendered the actual card in Chrome with a 455px desktop card and a 320px card in a 390px phone viewport. Compared the previous stylesheet with the current one using identical sample states and artwork. The simulated rating and TV mark disappeared at both widths. The app logo, title, pause button and progress kept their positions, and the artwork URL stayed the same.
- Checked unmarked artwork and a wrapped long title at both widths. The left-aligned crop removes about 10% in the marked sample. The narrow long-title sample needed a taller artwork area and displayed roughly 75% of the image width. The pause button remained 48px wide, focusable and reachable by pointer.
- Local checks passed 27 model tests and 30 Chrome checks. Preview evidence was kept locally.
- The owner accepted both previews and requested one Home Assistant update with the next item. Checking the crop against the original marked artwork in Home Assistant remains open.

## Silo episode preview and upstream API check — 18 November 2026

- Added a fictional Silo episode to the local demo using the card's existing Home Assistant episode fields. Chrome rendered the cropped backdrop at 455px desktop and 320px phone widths. Both showed the series title and one episode line, omitted the supplied sample synopsis, and retained the logo, 48px playback button and progress. Mock pause/resume retained the details and changing to a title-only movie cleared them. Generated artwork and preview screenshots were retained locally.
- The [18 November upstream session contract](https://github.com/Silo-Server/silo-server/blob/7ea46c8258e5ad4a532cbde429c878fec9eed47f/internal/apiv2/admin_sessions.go#L20-L54) includes optional series, episode and numbering fields alongside account, profile, device, session and content identity. The previously sampled build also defined the episode fields. The [narrower summary response](https://github.com/Silo-Server/silo-server/blob/7ea46c8258e5ad4a532cbde429c878fec9eed47f/internal/apiv2/admin_sessions.go#L344-L358) includes episode fields but omits the identities needed to map playback reliably to a room.
- The [upstream key scopes](https://github.com/Silo-Server/silo-server/blob/7ea46c8258e5ad4a532cbde429c878fec9eed47f/docs/api-keys-api.md#user-scopes) now document profile-scoped `catalog:read` for catalogue lookups. Prefer the existing Shield/Home Assistant data if it supplies the fields. If it falls short, verify the installed server's session fields and consider a scoped Home Assistant read with the owner's approval. A separate catalogue lookup is only useful if required episode fields are missing. Installed capabilities, live data retrieval, room isolation and transitions remain untested. No Silo or Home Assistant credentials or runtime integration were used for this preview.

## Silo episode source check — 18 November 2026

- During the owner-run episode test the Cast and universal entities lacked series and episode detail. A matching catalogue item supplied these fields. This established the feasibility of lookup by current item ID. Installed transitions and profile handling remained open.

## Silo catalogue key check — 24 November 2026

- An owner-run read-only lookup with catalogue scope returned a matching item ID and all four episode fields. Offline tests covered profile selection, request paths, field validation and failure handling. This did not test playback control.

## Silo episode enrichment implementation — 24 November 2026

- This manual sensor prototype was superseded by the [one-time setup](#one-time-silo-setup-and-automatic-room-matching--24-november-2026).
- The optional Home Assistant sensor platform watches each configured media player. It resolves the configured catalogue profile, reads an episode only for a player reporting active Silo playback and a usable item ID, and keeps the API key in the Home Assistant process. HTTPS lookups refuse redirects. Each player clears its old result on a playback change, discards superseded replies and retries temporary failures with increasing delays. The sensor excludes the item ID and episode fields from its recorder attributes.
- The card rechecks the current app, confirmed playback state, source entity and item ID before using the four episode fields. Ordinary player data still supplies artwork, progress and controls. Local tests passed **31/31** media-model checks, **6/6** Python checks with simulated Home Assistant and HTTP, and **31/31** Chrome browser checks. The browser exercised selecting a third room, keeping the control directed at that player, and clearing the episode line on transition to a movie while the previous result was still present. The browser harness used sample data.
- Independent source review identified same-item recovery after a longer outage, sensor removal and re-addition during a lookup, redacted setup feedback, and the need to document which players use the configured account. The implementation and setup notes address these findings. The installed integration, real playback transitions, original artwork crop and second room remain to be checked together on Home Assistant.

## Combined Silo and artwork install package — 24 November 2026

- The 17-file test package passed integrity and source comparisons. Owner output confirmed upload and extraction. The manual setup was superseded by [one-time setup](#one-time-silo-setup-and-automatic-room-matching--24-november-2026).

## One-time Silo setup and automatic room matching — 24 November 2026

- The manual sensor was superseded by one-time setup through the Home Assistant UI. The revised integration checks the HTTPS server and account key, lists available profiles, and verifies catalogue access before saving the chosen profile. The card asks for episode details for its existing configured media players. Home Assistant checks each requester's permission and the player's current item, and the card discards replies for obsolete playback, rooms or connections.
- Local checks passed **11/11** Python tests with simulated Home Assistant and Silo, **32/32** media-model tests, and **34/34** Chrome browser checks with sample data. Coverage included access validation, denying requests for unreadable players, preserving the key on its configured origin, detecting playback round trips, and matching three room players without per-room metadata configuration. Independent review checked the Home Assistant setup and permission APIs. See the later installed checks below.
- All 20 local test package entries matched source. Font redistribution remains restricted.

## Shield Cast reporting — 16 December 2026

- After intermittent failures the Cast entities reported off during confirmed playback. A Cast rollback on two verified test devices and an entity mapping repair restored reporting. Both mappings survived a restart. The owner confirmed title, artwork and advancing progress. The cause of identifier changes and the effect of each intervention in isolation remain unknown. Automatic update behaviour was not verified.

A Cast status request launched the default receiver and interrupted playback during diagnosis. Avoid active receiver probes during viewing. Use existing Home Assistant states for the display check.

## Installed Silo setup

On 16 December the owner confirmed the package checksum, backup, integration setup, resource switch and successful display. Installed failure and recovery checks remain open.

## Simultaneous Silo playback

On 16 December owner screenshots showed independent movie and episode displays, progress and artwork across two players. Room switching worked and ending one stream left the other intact.

These observations cover the settled display. They do not establish the metadata source, transient behaviour during loading, delayed response handling or control isolation. The owner accepted episode coverage on one player.

## Silo playback control tests

On 16 December 2026 the owner reported that Pause and Play briefly showed a spinner but did not change playback. Direct Home Assistant Cast actions also reported success without changing playback. Physical pause worked and the card showed Paused with Play available. The universal player configuration reviewed for the earlier case used a single Cast child.

On the verified test device running Silo 1.2.0, a direct ADB Play key changed the active media session from paused to playing at normal speed. Video presentation timestamps and audio counters advanced. A separate Pause key stopped both counters and the session remained paused across two samples three seconds apart. This establishes device-side control only. HA routing and feedback for Android commands remain unverified.

The file log was unavailable. Filtering HA Core logs returned no matching session warning or playback error. This cannot establish whether Cast delivered the commands. The failing component and any previous working Silo Cast control version remain unknown.

## Silo source checkpoint — 16 December 2026

The 7 December comparison matched all 20 owner ZIP entries to the workspace, which still contained untracked integration files and tests. The staged checkpoint includes the integration, card changes, demo, setup instructions and tests.

Both the workspace and a clean Git index export passed 32 Node model tests, 11 offline Python integration tests and 34 headless Chrome browser checks. After mapping the versioned dashboard folder to the repository root, 19 of 20 files in the 24 November setup ZIP matched the Git index byte for byte. Only `assets/fonts/Satoshi-Bold.woff2` was absent by design. See the [font notice](assets/NOTICE.md#local-title-font).

These checks used simulated playback and Home Assistant data. The installed checks above are separate. Full acceptance, audit fixes and distribution remain open.
