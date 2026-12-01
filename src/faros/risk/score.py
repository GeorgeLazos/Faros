"""Combines flags and exposure into a score per ship, over time.

Flags of one group stack without passing 100, the same behaviour weighs more over an
exposed place, and a score fades when the ship does nothing new (in the hackathon it
halved every 24 hours). Gives each ship its score at any moment, its peak, and the
sentence that explains it.

The numbers come from config/risk.toml.

From the hackathon: the second half of ai/risk.py. Plan step 11. Not written yet.
"""
