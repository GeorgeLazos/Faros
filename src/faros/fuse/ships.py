"""Builds the one list of all ships: the single source of truth.

A ship with AIS is one ship for the whole period, however often the radar saw it. A
radar sighting with no AIS is its own ship, because a ship without identity cannot yet
be followed from one radar pass to the next (plan step 16 changes that).

Every sighting ends as matched or dark.

From the hackathon: ai/ships.py. Plan step 8. Not written yet.
"""
