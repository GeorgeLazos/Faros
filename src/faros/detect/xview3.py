"""The main detector: a neural network trained on the xView3 Sentinel-1 dataset.

It looks at three layers per tile (the two radar images and the seabed depth) and
returns, per ship, a box, a confidence, a guess whether it is a fishing vessel, and a
length. In the hackathon it found 86% of ships of 80 to 150 m, against 80% for CFAR.

The model code (allenai/sar_vessel_detect) and its weights are downloaded separately
and never committed. The licence of the model's training data is still to be verified.

From the hackathon: ai/xview3.py. Plan step 7. Not written yet.
"""
