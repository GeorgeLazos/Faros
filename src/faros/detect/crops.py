"""Cuts a small picture around each ship the detector found.

It lives in detect/ because it needs the ship positions, so it can only run after
detection. The picture is cut from the full scene, centred on the ship, never from a
tile, so a ship on a tile border is whole. Two files per ship: the data for analysis or
training, and a picture for the frontend. A radar pixel is 10 m: the picture shows shape,
size and direction, not detail, and the colour is only for display.

From the hackathon: preprocessing/sentinel1/crops.py. Plan step 7. Not written yet.
"""
