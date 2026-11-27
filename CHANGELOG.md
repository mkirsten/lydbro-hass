# Changelog

All notable changes to this integration are documented here.

## [1.1.0] - unreleased

- Support for the Beosound Essence Remote (Lydbro One firmware 1.4.0 and
  later can pair with either a Beoremote One or an Essence). Works with
  earlier firmware too; only the Essence needs 1.4.0. Its four
  buttons arrive as Play, Next, Previous and Mute. The button event
  entity and the device triggers now also know its button-plus-wheel
  combinations, for example "Mute + Volume Up". On an Essence a long
  press arrives as a hold on its own, without a click first, so an
  automation on the long press does not also run the short-press one.
  Long presses and button-plus-wheel combinations are only sent when
  they are switched on for that button on the bridge (its Essence page,
  Custom, "Only send to HA system" or a speaker / TV command). Out of the box they are off, which is what lets the
  buttons act the moment they are pressed.
- The Previous key is now known, like Next: its presses arrive as
  events and device triggers (they used to be dropped), and there is a
  new virtual "Previous" button.
- The entities that describe the paired remote are now named for either
  remote: "Remote link", "Remote battery" and "Remote" (they were
  "Beoremote link", "Beoremote battery" and "Beoremote"). Only the
  displayed names change. Entity IDs of an existing installation stay as
  they are, so automations and dashboards keep working; a name you set
  yourself is kept.
- "Remote link" turns off while an Essence remote sleeps between uses.
  That is the remote saving battery, not a fault.
- Fix: if setting up the integration is interrupted (Home Assistant
  stopping or reloading it at that moment), its connection to the bridge
  is now closed. It used to keep running in the background, which could
  leave two connections to the same bridge until the next restart.
- "Remote battery" shows the last known level also while the remote is
  not connected (it used to read Unavailable then, which for an Essence
  was nearly always). It is unavailable only until a level has been read.

## [1.0.2] - 2026-10-10

- Ready for Home Assistant 2027.8: the device lookup behind Beoremote
  button, scene and menu events now uses the config-entry-scoped
  registry API added in HA 2026.8, so HA 2026.9+ no longer logs a
  deprecation warning. Older HA versions keep using the previous
  lookup. No behaviour change.

## [1.0.1] - 2026-09-12

- The logo at the top of the README now shows in the HACS repository
  page. No functional changes.

## [1.0.0] - 2026-09-12

First stable release. The integration has been running against the
1.0 firmware since its first customer unit shipped, and the version
now says so.

- Fix: the "Beoremote link" binary sensor (and the battery sensor's
  availability, which follows it) stayed on after the remote
  disconnected. Pushed state changes carry booleans as the strings
  "true" / "false", and the string "false" was being read as true.
  Only a full snapshot after an HA reconnect ever corrected it.
  Boolean state keys are now coerced the same way numeric ones are.
- Spelling: "Beoremote" everywhere (Bang & Olufsen's own styling,
  lowercase r). Display names of the link, battery, pairing and
  disconnect entities change accordingly; entity IDs are unaffected.

## [0.2.6] - 2026-07-04

Discoverability release for the HACS default-store submission.

- HACS display name now includes "Bang & Olufsen Beoremote One" so
  in-store search finds it by B&O terms.
- HACS validation runs the brands check for real (icons ship in the
  integration's own `brand/` directory, HA ≥ 2026.3.0 style).
- README/HACS info page copy fixes; no code changes.

## [0.2.5] - 2026-07-04

First public release (HACS custom repository).

- Canonical Beoremote One button-name cleanup across triggers,
  events, and services (`Select` confirmed as the wire name).
- New `tv_send_key` and `tv_launch_app` services; full Beoremote
  button set exposed.
- Battery sensor hardened: no longer unavailable when the remote
  is disconnected, and null battery values no longer crash the
  sensor.
- Dropped the BLE-out-of-range repair issue (noise - BLE link
  binary sensor covers it).

## [0.2.0] - Unreleased

**Breaking**: wire protocol bumped to v2. Requires Lydbro One
firmware ≥ 0.13.0 - older firmware will be rejected on
`hello_ack` with `unsupported_version`.

- Dropped HA→bridge→Sonos/TV proxy services. The bridge still
  drives Sonos / TVs in response to Beoremote button presses; HA
  controls them through its own integrations, not through Lydbro.
- Dropped the `rescan_discovery` service and button. Discovery
  runs on every boot, so the existing **Reboot** button covers it.
- Added **Reset Beoremote pairing** admin button - clears all BLE
  bonds on the bridge and reboots, letting any Beoremote pair
  fresh.

## [0.1.0] - Unreleased

Initial release.

- Native TCP v1 client with auto-reconnect
- Zeroconf discovery (`_lydbro._tcp`)
- Config flow (discovered + manual)
- Event entities: button, menu, scene
- Sensors: battery, boot_phase, firmware, IP
- Binary sensors: BLE link, ethernet, safe_mode
- Button entities: reboot, rescan, BLE disconnect
- Services: send_remote_key, rescan_discovery
