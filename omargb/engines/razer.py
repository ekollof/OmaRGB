"""Razer laptop keyboards via the OpenRazer sysfs node. Replaces omarchy-theme-set-keyboard-razer."""

import os
from pathlib import Path

from omargb.catalog import Target
from omargb.theme import Theme

SYSFS = Path("/sys/bus/hid/drivers/razerkbd")


class Razer:
    name = "razer"

    def apply(self, theme: Theme, targets: list[Target], dry_run: bool) -> str | None:
        if not targets:
            return None
        colour = theme.solid_hex()
        if dry_run:
            return f"razer dry-run {colour}"
        nodes = [
            node
            for node in sorted(SYSFS.glob("*/matrix_effect_static"))
            if os.access(node, os.W_OK)
        ]
        if not nodes:
            return "razer: lighting interface unavailable"
        try:
            for node in nodes:
                node.write_bytes(bytes(theme.solid))
        except OSError:
            return "razer: write failed"
        return f"razer {colour}"
