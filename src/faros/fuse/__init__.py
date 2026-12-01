"""Join radar sightings with AIS into one list of ships.

This is the core of Faros: a sighting that matches an AIS ship gets that ship's name;
a sighting that matches nothing, after the rules in rules.py, is a dark-vessel candidate.
"""
