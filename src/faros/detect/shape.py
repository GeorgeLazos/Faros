"""Measures a ship in its radar picture: its length and the line it lies on.

The ship is the bright blob in the middle of the picture. The direction of the blob's
long axis is the bearing (0 to 180 degrees). The radar cannot tell bow from stern for
sure, so the heading is a weighted guess. Known limit: the radar often measures a long
ship too short.

From the hackathon: ai/shape.py. Plan step 7. Not written yet.
"""
