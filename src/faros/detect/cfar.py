"""The baseline detector: CFAR, no machine learning.

A pixel is a ship candidate when it is much brighter than the ring of sea around it.
Bright pixels that touch are grouped into one object, and its centre, length and
brightness are measured. It needs no model and no GPU, and it is the yardstick that
shows what the neural network adds.

From the hackathon: ai/cfar.py. Plan step 7. Not written yet.
"""
