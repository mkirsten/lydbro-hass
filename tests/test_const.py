"""Consistency checks on the button name lists.

``KNOWN_BUTTONS`` drives the virtual remote-key button entities, so every
name on it needs a translated entity name; a missing one shows up in Home
Assistant as a button with no label.
"""

from __future__ import annotations

import json
from pathlib import Path

from custom_components.lydbro.button import _virtual_key_entity_key
from custom_components.lydbro.const import ESSENCE_BUTTONS, EVENT_BUTTONS, KNOWN_BUTTONS

COMPONENT = Path(__file__).parent.parent / "custom_components" / "lydbro"


def test_previous_is_a_known_button() -> None:
    """A Beoremote One has a Previous key, next to Next."""
    assert "Previous" in KNOWN_BUTTONS
    assert "Previous" not in ESSENCE_BUTTONS


def test_essence_play_key_is_called_play() -> None:
    """The firmware names the Essence's first key Play, never Play/Pause."""
    assert "Play/Pause" not in EVENT_BUTTONS
    assert not any(name.startswith("Play/Pause") for name in EVENT_BUTTONS)
    assert "Play + Volume Up" in ESSENCE_BUTTONS


def test_no_name_is_listed_twice() -> None:
    assert len(EVENT_BUTTONS) == len(set(EVENT_BUTTONS))


def test_every_known_button_has_a_translated_entity_name() -> None:
    for filename in ("strings.json", "translations/en.json"):
        names = json.loads((COMPONENT / filename).read_text())["entity"]["button"]
        for button in KNOWN_BUTTONS:
            key = f"remote_key_{_virtual_key_entity_key(button)}"
            assert key in names, f"{filename} has no {key} (for {button!r})"
