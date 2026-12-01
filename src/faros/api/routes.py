"""The questions the frontend can ask, one function each.

  ships on the visible part of the map
  one ship with its flags and scores
  a ship's track
  a ship's heatmap
  every ship's position and score at slider time t
  the map layers: cables, pipelines, protected areas, exposed pieces

Score fading and position interpolation happen here, once, and not in the frontend.

New: replaces ai/export.py. Plan step 12. Not written yet.
"""
