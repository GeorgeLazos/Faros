"""Python path: raw scene to a calibrated, noise-cleaned, map-placed image in dB.

  1. calibration: raw numbers become the physical radar brightness
  2. thermal noise removal: the receiver's own noise is subtracted
  3. placing on the map: from radar geometry onto a north-up grid of 10 m pixels
  4. dB: the scale the detectors expect

Needs no ESA SNAP, so it is the fallback when SNAP is not installed. Known limit: it
puts ships 30 to 90 m too close to the satellite, because it places the image on the
reference ellipsoid and not on the real sea level. snap.py does not have this error.

From the hackathon: preprocessing/sentinel1/calibrate.py. Plan step 4. Not written yet.
"""
