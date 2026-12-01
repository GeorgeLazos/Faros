"""Fetch the raw data: AIS days and radar scenes.

Kept apart from preprocess because downloading fails for different reasons (network,
logins) than processing does. One file per source.
"""
