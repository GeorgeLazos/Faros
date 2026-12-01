"""Reads a Sentinel-1 scene: the .SAFE folder, or the zip as downloaded.

Per polarisation (VV and VH) a scene holds the raw radar image, its timing and
geometry, a grid of latitude/longitude tie points, the table that turns raw numbers
into radar brightness, and the thermal noise to subtract.

This file only reads. The maths that uses these tables is in calibrate.py.

From the hackathon: preprocessing/sentinel1/safe.py. Plan step 4. Not written yet.
"""
