"""Reads the settings files in config/ and hands the values to the rest of the code.

There is one settings file per area (config/denmark.toml: the area, the dates, where
the dataset and the outputs live) and one for scoring (config/risk.toml: the points
per flag). The values are checked once, here: a missing folder, or a start date after
the end date, stops the run at once with a clear message.

No other file reads a settings file, and no other file holds an area, a date or a
data path. That is what lets Faros run on another area by editing the settings only.

New. Plan step 1. Not written yet.
"""
