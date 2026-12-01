"""Pairs the radar sightings of one scene with the AIS ships that were there.

  1. every AIS ship near the scene gets its position at the exact radar time
  2. a moving ship appears shifted in a radar image; the AIS position is moved the
     same way so the two line up
  3. sightings and ships are paired one-to-one by smallest distance, within 1 km
  4. sightings at known wind turbines and platforms are set aside

What is left unpaired goes to rules.py.

From the hackathon: ai/match.py. Plan step 8. Not written yet.
"""
