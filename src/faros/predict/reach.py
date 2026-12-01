"""How far a ship could have gone: its reach area.

The sea a ship could reach some hours after it was last seen, from how fast ships of
its size really travel in the AIS paths. Distance is measured over water, so the area
bends around land. It is the outer limit the heatmap stays inside.

The sea grid is built per area, in tiles, not as one grid of Danish waters.

From the hackathon: ai/reach.py. Plan step 9. Not written yet.
"""
