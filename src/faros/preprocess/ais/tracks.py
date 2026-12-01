"""Where each ship was: its path and its identity, from AIS in the common format.

  paths      one position per ship every 5 minutes
  identity   every name, call sign and destination a ship broadcast

It also answers "where was this ship at time t", which matching needs for the exact
moment a radar image was taken. It works one day at a time and adds to what is there.

What happened along the path (stops, silences, jumps) is in events.py.

From the hackathon: preprocessing/ais/tracks.py and run.py. Plan step 3. Not written yet.
"""
