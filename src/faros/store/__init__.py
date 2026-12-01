"""The database: the one place every step reads from and writes to.

Steps hand data to each other through it, it remembers which days and radar scenes
are already processed, and the backend answers the frontend from it. Raw data (AIS
files, radar images, ship pictures) is not stored in it, only where those files are.
"""
