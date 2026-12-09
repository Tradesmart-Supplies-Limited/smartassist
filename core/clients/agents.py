# Copyright © 2026 Tradesmart Supplies Limited. All rights reserved. Developed by Maurille Khonde.
"""The DRC clearance agents the manager can choose in Step 3, shared by BMS and GCK.

"As the sample shows" stays the default, and "Another agent" lets the manager type one that is not listed.
These are business contacts, allowed in git by the owner (2026-10-14 and 2026-12-01).
To add an agent: add one line below, run the checks and make a new installer.
"""

DRC_AGENTS = [
    {"company": "MALABAR RDC", "name": "Pacafic", "mobile": "+243 995 527 463"},      # BMS sample YS-BMS10-288
    {"company": "Cargo Congo", "name": "Benjamin", "mobile": "+243 853 288 730"},     # BMS sample YS-BMS09-003
    {"company": "S.A.S CLEARING", "name": "Benjamin", "mobile": "+243 853 288 730"},  # GCK sample YS-GCK03-026
]

# Extra agents offered for GCK only (owner's request, 2026-12-09: "instead of me adding it every time").
GCK_EXTRA_AGENTS = [
    {"company": "S.A.S CLEARING", "name": "Patient", "mobile": "+243 995 561 557"},
]
