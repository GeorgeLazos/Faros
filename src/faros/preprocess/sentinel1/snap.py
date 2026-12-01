"""SNAP path: the same job as calibrate.py, done by ESA SNAP. The default path.

SNAP is ESA's own Sentinel-1 software. Its positions are the accurate ones, and the
detection model was trained on images made with it. This file starts SNAP's
command-line tool (gpt) with the recipe in snap_graph.xml, then copies the result onto
exactly the pixel grid calibrate.py uses, so every later step works with either path.

Needs ESA SNAP installed. Where gpt is found comes from the settings.

From the hackathon: preprocessing/sentinel1/snap.py. Plan step 4. Not written yet.
"""
