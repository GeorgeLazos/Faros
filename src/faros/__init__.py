"""Faros: finds ships that sail without identifying themselves.

The folders are in the order the data flows:
  ingest      fetch the raw data
  preprocess  make it usable
  detect      find ships in radar images
  fuse        join radar sightings with AIS into one ship list
  predict     where a dark ship is likely to go
  risk        what each ship did, and how exposed the place is
  api         the backend the frontend talks to

Each folder builds on the ones before it and never reaches forward. Three things are
shared by all of them: store (the database), config.py (the settings) and geo.py
(the map maths).
"""
