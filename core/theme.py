# Copyright © 2026 Tradesmart Supplies Limited. All rights reserved. Developed by Maurille Khonde.
"""The desktop window's colours and fonts. Colours come only from assets/theme.toml."""
import tomllib

from core.job import resource

with open(resource("assets", "theme.toml"), "rb") as _f:
    COLORS = tomllib.load(_f)["colors"]

FONT = "Segoe UI"                 # Windows' own font: nothing to download or install
VERSION = "2.5.2"                 # 2.0 desktop; 2.1 flat ZIP; 2.2 BMS follows the sample; 2.5 agent choice; 2.5.1 GCK S.A.S / Patient; 2.5.2 DRC loading order
