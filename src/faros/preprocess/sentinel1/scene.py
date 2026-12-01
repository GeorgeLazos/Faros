"""Takes one Sentinel-1 scene from the raw zip to files the detectors can read.

The conductor of this folder. In order: read the scene (safe.py), calibrate it
(snap.py, or calibrate.py as the fallback), make the depth layer and the sea mask
(landmask.py), list the tiles (tiles.py), draw a preview (quicklook.py). Only the part
of a scene inside the work area is processed; a scene that does not touch it is skipped.

It keeps the list of scenes with their status, so a finished scene is skipped on the
next run, and it deletes the large intermediate files once detection is done (a
preprocessed scene is up to 2.5 GB).

From the hackathon: preprocessing/sentinel1/run.py. Plan step 4. Not written yet.
"""
