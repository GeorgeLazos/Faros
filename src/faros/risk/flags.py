"""What a ship did: one flag per suspicious thing.

A flag has a ship, a time, a place, a number, one sentence to show, and points. Groups:
general (no AIS, silences, false positions, watchlist), cable and pipeline, fishing in
protected areas, smuggling. A ship that is probably just working (a pilot boat, a ship
in an anchorage) keeps its flag at a fraction of the weight.

The points come from config/risk.toml. A flag is a reason for a person to look, not proof.

From the hackathon: the first half of ai/risk.py. Plan step 11. Not written yet.
"""
