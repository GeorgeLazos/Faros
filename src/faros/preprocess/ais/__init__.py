"""AIS: from raw messages to one clean path per ship.

One reader file per source; danish.py is the first. Every reader hands over the same
common format, so tracks.py (where each ship was), events.py (what happened along the
way) and every later step never see where the data came from.
"""
