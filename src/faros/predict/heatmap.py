"""Where a ship most likely is in the 10 hours after it was last seen.

Built from how past ships sailed from the same spot, mixed with a simple model when few
past ships exist. Made for every dark ship, and for every AIS ship whose signal fell
silent while sailing; for the second kind, where it was heard again is the answer the
map can be checked against.

The benchmark: hide the AIS of ships the radar saw and score the prediction against
where they really went. Hackathon version: 14% of the heat within 5 km of the true
position, 14 times better than the reach area alone. Three measured improvements are
waiting for a decision (see docs and PLAN.md).

From the hackathon: ai/heatmap.py. Plan step 9. Not written yet.
"""
