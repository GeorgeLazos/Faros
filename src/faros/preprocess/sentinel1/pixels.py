"""Where and when each pixel of a Sentinel-1 image was taken.

  - image pixel to latitude/longitude, and back
  - the exact time the radar passed over a pixel. A scene takes about 25 seconds to
    record, and matching needs the moment each ship was imaged, not one time per scene

Kept here and not in geo.py because it only exists for Sentinel-1; another sensor gets
its own.

From the hackathon: ai/geo.py. Plan step 4. Not written yet.
"""
