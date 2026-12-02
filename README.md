# Faros

**Finding ships that do not want to be found.** Faros (Greek for lighthouse) compares
satellite radar images with ship radio broadcasts to spot vessels sailing without
identifying themselves, and judges how much attention each one deserves.

> **Status: rebuild in progress.** Faros began as a prototype built in a few days at the
> CASSINI Hackathon (Dublin, November 2026). This repository is the careful rebuild of
> that prototype. The results below come from the prototype; the code here is being
> brought over one tested step at a time. See [PLAN.md](PLAN.md) for where it stands.

## The problem

Ships are required to broadcast their identity and position over AIS, a radio system
anyone can listen to. A ship that wants to hide switches it off. Europe's seabed carries
the cables and pipelines its internet, power and gas depend on, and several have been
damaged in recent years by ships that were hard to trace afterwards.

Radar satellites do not depend on a ship's cooperation. Sentinel-1 sees every large
vessel, day or night, through cloud. A ship the radar sees but AIS does not is a
**dark-vessel candidate**.

## How it works

1. **Radar images.** Sentinel-1 scenes are calibrated, cleaned of noise and mapped to
   10 m pixels.
2. **Ship detection.** A neural network finds ships in each image and measures their
   length and direction.
3. **AIS tracks.** A day of raw AIS messages becomes one clean path per ship, with its
   stops, silences and identity changes.
4. **Matching.** Each radar sighting is compared with every AIS ship at the moment the
   image was taken. A match gives the sighting a name. No match makes it a candidate.
5. **Filtering.** Rules remove what only looks like a dark ship: radar echoes of a large
   ship nearby, wind turbines, and ships whose AIS was simply not received for a while.
6. **Prediction.** For each dark ship, a heatmap shows where it could be over the next
   10 hours, built from how past ships sailed from the same spot and how ships with similar attributes (size,length,direction) travel (Cross referencing) Also if the ship had previous AIS data before going dark it can contribute.
7. **Risk.** Each ship gets flags for what it did (stopping over a cable, meeting another
   ship offshore, going silent) and a score that builds up and fades over time.

## Results from the prototype

Five days (15 to 19 November 2024) in Danish waters, 20 radar images:

| | |
|---|---|
| Ships broadcasting AIS | 2,421 |
| Radar sightings | 587 |
| Sightings matched to an AIS ship | 530 |
| Dark-vessel candidates | 57, of which 11 could be a known ship |

The filtering mattered: an earlier version listed 74 candidates. Checking them against
the radar pictures and the raw AIS showed 17 were echoes, fixed objects or known ships.

The heatmap was tested by hiding the AIS of 512 ships the radar had seen and checking
the prediction against where they really went:

- It puts **14 times more heat** near the ship's true position than a plain
  "how far could it have sailed" circle.
- After 3 hours, the area to search is **36 times smaller** (612 km² instead of 22,090 km²).

## What it does not claim

- **A candidate is not a verdict.** A ship without AIS may be a warship, or a ship whose
  signal was not picked up. Shore stations lose ships even 44 km out.
- **A silence is not proof** that a ship switched its AIS off.
- **A score ranks ships for a person to look at.** The points are first estimates and
  have not been tuned against known incidents.
- **The radar misses small boats.** It sees about 9 in 10 ships over 80 m, 2 in 3 between
  30 and 80 m, and 1 in 5 under 30 m.

## Where it is going

The full plan is in [PLAN.md](PLAN.md). In short:

- Rebuild each step with tests, using the prototype's numbers as the first checks.
- Replace the one-off data export with a backend the map talks to directly.
- Score places as well as ships: a cable in shallow, busy water is more exposed than one
  in deep, quiet water.
- Add more days, then Sentinel-2 optical images, then trained models for a ship's heading
  and likely path.
- Deeper research into Drone dispatch and tracking technology

## Running it

There is nothing to run yet. Instructions will be added here as each step lands.

## Data sources

| Data | Source | Note |
|---|---|---|
| Radar images | Copernicus Sentinel-1 | Contains modified Copernicus Sentinel data |
| AIS | Danish Maritime Authority | |
| Telecom cables | TeleGeography | Non-commercial use only |
| Power cables, pipelines | OpenStreetMap contributors | |
| Protected areas | EMODnet Human Activities, HELCOM | |
| Sea borders | Flanders Marine Institute, Marine Regions | |
| Depth | GEBCO | |
| Fixed structures at sea | Global Fishing Watch | Non-commercial use only |
| Watchlist | OpenSanctions | Non-commercial use only |
| Detection model | Pretrained xView3 model (allenai/sar_vessel_detect) | Licence of its training data still to be verified |

No data is stored in this repository.
