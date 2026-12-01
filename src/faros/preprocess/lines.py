"""Cuts cables and pipelines into pieces of about 1 km, each with the depth under it.

Takes the seabed lines (telecom cables, power cables, gas and oil pipelines) and the
depth grid, both named in the settings. Gives one row per piece: which line, where,
how deep. Lines that are no longer in use are left out (Nord Stream, blown up in 2022).

The exposure step (risk/exposure.py) builds on these pieces.

New. Plan step 5. Not written yet.
"""
