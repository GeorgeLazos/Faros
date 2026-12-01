"""Map maths shared by every step.

  - the distance between two positions
  - latitude/longitude to metres and back. The projection is picked from the area
    in the settings; it is not fixed to the zone that covers Denmark
  - the distance from a point to the nearest coast, port or seabed line

Written once here, so the same formula is not repeated in several files. Nothing in this
file knows about a particular sensor: the radar-pixel maths is in
preprocess/sentinel1/pixels.py.

New: in the hackathon these formulas were spread over several files.
Grows from plan step 3 onwards, as steps need it. Not written yet.
"""
