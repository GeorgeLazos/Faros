"""Find ships in radar images.

Every detector writes the same sighting record: time, position, length, direction,
confidence, sensor, picture. A detector for another sensor later (Sentinel-2) writes
that same record, so matching, risk and the heatmap never need to know the sensor.
"""
