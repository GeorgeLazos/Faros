"""Finds and downloads Sentinel-1 radar scenes for an area and a range of dates.

It asks the Copernicus catalogue which scenes touch the area, and downloads the ones
not on disk yet (about 1.7 GB each, kept zipped). The Copernicus login is read from
the .env file, which is never committed.

New: in the hackathon the scenes were downloaded by hand. Plan step 6. Not written yet.
"""
