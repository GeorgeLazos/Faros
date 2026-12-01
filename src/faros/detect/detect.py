"""Finds the ships in one preprocessed scene.

Reads the scene tile by tile, gives each tile to a detector (the neural network in
xview3.py, or cfar.py as the baseline), keeps each ship once, and gives every ship its
latitude/longitude and the exact time the radar passed over it. The result is written
as sighting records.

From the hackathon: ai/detect.py. Plan step 7. Not written yet.
"""
