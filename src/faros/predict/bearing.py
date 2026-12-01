"""The best direction we can give each radar sighting.

Three sources, best first: the ship's own AIS course; the long axis of the ship in its
radar picture (detect/shape.py); the direction other ships usually travel at that spot.
Gives the line the ship lies on, the more likely way along it, and how likely that way
is right.

From the hackathon: ai/bearing.py. Plan step 9. Not written yet.
"""
