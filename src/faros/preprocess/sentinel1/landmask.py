"""Seabed depth and the sea mask, on the same pixel grid as the scene image.

Depth is the detection model's third input, next to the two radar images. The sea mask
says where the detectors may search: open sea yes; land, a strip along the coast,
places with no radar data, and everything outside the work area no. Land is bright and
full of ship-like corners (buildings, harbour cranes), so only the sea is searched.

The coastline, the depth grid and the work area all come from the settings.

From the hackathon: preprocessing/sentinel1/landmask.py. Plan step 4. Not written yet.
"""
