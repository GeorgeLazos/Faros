"""The rules that keep things that are not dark ships off the list. One function each.

  duplicate      a long ship detected twice
  echo           the radar echo of a large AIS ship beside the sighting
  fixed object   the same spot in two passes with no AIS (a turbine, a platform)
  quiet ship     an AIS ship not heard around the pass, found where it would have sailed to
  out of range   no AIS and too far from shore to be heard (the distance is a setting
                 of the AIS source)
  possible ship  stays dark, but names a known ship that could explain it

Each rule came from a real case checked on radar pictures or raw AIS, and each gets a
test built on that case. In the hackathon they took the dark list from 74 to 57.

From the hackathon: split out of ai/ships.py and ai/match.py. Plan step 8. Not written yet.
"""
