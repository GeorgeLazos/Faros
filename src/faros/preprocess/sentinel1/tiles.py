"""Cuts a scene into overlapping tiles for the detectors.

Tiles are 800 x 800 pixels (8 km) with 100 pixels of overlap, the size the detection
model was trained on. Each tile owns a "core"; a ship is kept only by the tile whose
core contains it, so a ship in an overlap strip is not counted twice.

From the hackathon: preprocessing/sentinel1/tiles.py. Plan step 4. Not written yet.
"""
