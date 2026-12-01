"""What happened along each ship's path: stops, silences and jumps.

  stops      where and how long, with the nearest port and the nearest seabed line
  silences   when a ship stopped being heard while it was sailing, for how long, and
             where it was heard again
  jumps      positions that leap away and back (false positions, or two transmitters
             using one identity)

Built from the paths that tracks.py makes. They are recorded here, once, as facts; the
risk step later decides what they are worth. A silence is not proof that a ship switched
its AIS off: shore stations lose ships on their own.

From the hackathon: stops were in preprocessing/ais/run.py; silences and jumps were
computed later, in ai/risk.py. Plan step 3. Not written yet.
"""
