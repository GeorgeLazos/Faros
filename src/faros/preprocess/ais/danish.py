"""Reads one day of raw AIS from the Danish Maritime Authority.

A day is one CSV of about 19 million rows. This file reads it, keeps the ships
(Class A and B) inside the work area, and converts it to the common format every AIS
reader must produce: ship id, time, position, speed, course, status, and the identity
fields the ship broadcast.

Another source later (Norwegian, satellite AIS) gets its own file beside this one.

From the hackathon: preprocessing/ais/run.py and the loading half of
preprocessing/ais/tracks.py. Plan step 3. Not written yet.
"""
