# Faros: build plan

Faros is GeoGuard rebuilt properly after the hackathon. This file is the plan we work from.
Tick a step when its "done when" is met. Last updated: 2026-12-01.

## Still open

- [x] **Fresh repo or hackathon history?** Fresh (2026-12-01). The hackathon repo stays
      as the archive.
- [ ] **George's other features.** A rough list, so each gets a place in the plan.
      Does not block steps 1 to 4.
- [ ] **Which hackathon rules still apply** (one main command per part, no test files).
      This plan assumes tests are now wanted.
- [ ] **The three measured heatmap improvements** (62% better together, two of them
      narrow the map). Decide at step 9.

## Design rule: Denmark first, any area later

The base product is built on Danish data. If more data arrives (another country, more
months), it must run without rewriting code. So nothing Danish is written into the code:

- The area, the dates and the data folders come from `config/faros.toml`.
- The map projection is picked from the area, not fixed to the zone that covers Denmark.
- Every AIS reader converts its source to one common format; the Danish reader is the first.
- The sea grid is built per area, in tiles, not as one grid of Danish waters.
- Rules that depend on the AIS source (leaving out sightings more than 60 km from shore)
  are settings, not constants.
- Map layers (cables, protected areas, depth) are named in the config, so a global source
  can replace a European one.

The test of this rule: pointing Faros at a second area is an edit of the config file.

## Folder structure

Created on 2026-12-01. Every file holds only a description of its purpose so far.

```
Faros/
  README.md  PLAN.md  CLAUDE.md  pyproject.toml  .gitignore
  config/
    denmark.toml        settings for one area; a second area is a second file
    risk.toml           points per flag
  src/faros/
    cli.py              the `faros` command, one sub-command per step
    config.py           reads the settings
    geo.py              shared map maths
    store/              db.py, tables/ (one file per table)
    ingest/             ais_danish.py, sentinel1.py
    preprocess/
      ais/              danish.py (reader), tracks.py (paths, identity),
                        events.py (stops, silences, jumps)
      sentinel1/        scene.py, safe.py, calibrate.py, snap.py, snap_graph.xml,
                        landmask.py, tiles.py, pixels.py, quicklook.py
      lines.py          cables and pipelines in 1 km pieces with depth
    detect/             detect.py, xview3.py, cfar.py, shape.py, crops.py
    fuse/               match.py, rules.py, ships.py
    predict/            bearing.py, reach.py, heatmap.py
    risk/               flags.py, exposure.py, score.py
    api/                app.py, routes.py
  web/                  frontend
  tests/                one test file per source file
  docs/
  data/                 git ignores everything here except its README
    raw/                as downloaded, never changed: ais/, sentinel1/, layers/
    processed/          made by Faros, can be rebuilt: scenes/, pictures/, faros.sqlite
    models/             the detection model's code and weights
```

Code is only in `src/`. Data is only in `data/`, which git ignores; the settings file
says where it is. The dataset itself is still in the hackathon project folder and moves
into `data/raw/` at step 3.

## The database

**What it is for**

- Handing data between steps (AIS paths go in, matching reads them, risk reads the result).
- Remembering which days and radar scenes are already processed.
- Answering the frontend quickly ("ships in this part of the map", "where was this ship at 14:00").
- Building up history: a ship on day 3 is the same row as on day 1.

**What it is not for:** raw data. AIS zips, radar images and ship pictures stay as files;
the database stores where they are.

**How it is built**

- SQLite for now: one file, no setup. Move to PostgreSQL only when several people use it
  at once or it runs as a live service.
- Not designed in one go. Each step adds its own tables.
- Core tables are facts and stay fixed: ships, positions, stops, silences, scenes,
  sightings, lines.
- Derived tables can be dropped and rebuilt: heatmaps, exposure, flags, scores.
  Rethinking the scoring never touches the core.
- A new feature is a new table, not a change to an existing one.

## Phase A: Foundation

- [ ] **1. Skeleton.** New git repo, the folder structure above, a config file for area,
      dates and data location.
      *Done when:* the project installs, one test runs, and it is pushed to GitHub.
- [ ] **2. Database setup.** An empty SQLite database and the way tables get added.
      No full design.
      *Done when:* one command creates the database.

## Phase B: Data in

- [ ] **3. AIS preprocessing.** Day by day, added to what is there: one path per ship
      (a position every 5 minutes), identity history, stops with the nearest port and
      line, silences, position jumps. Fix known warts (MMSI written as a decimal).
      *Tables:* ships, positions, stops, silences.
      *Done when:* 15 to 19 Nov gives the same 2,421 ships and 5,877 stops as the hackathon.
- [ ] **4. Sentinel-1 preprocessing.** A scene list with status so a finished scene is
      skipped. SNAP path for accurate positions, Python path as the fallback. Delete the
      large intermediate files after detection (a scene is up to 2.5 GB).
      *Tables:* scenes.
      *Done when:* the 20 scenes come out the same as before.
- [ ] **5. Seabed lines and depth.** Cables and pipelines cut into pieces of about 1 km,
      each with the depth under it (GEBCO grid, already on disk).
      *Tables:* lines, line pieces.
      *Done when:* every piece has a depth, checked on a few known spots.
- [ ] **6. Automatic download.** Fetch AIS days and radar scenes by area and date.
      *Done when:* a new day is added with one command and no manual downloads.

## Phase C: Finding ships

- [ ] **7. Detection.** CNN as the main detector, CFAR as the baseline. Every detector
      writes the same sighting record: time, position, length, direction, confidence,
      sensor, picture.
      *Tables:* sightings.
      *Done when:* same detections as the hackathon run.
- [ ] **8. Matching and ship list.** AIS matching, then the rules that keep false dark
      ships off the list: echoes of a ship beside the detection, fixed objects seen in
      two passes, ships whose AIS was quiet around the pass, sightings more than 60 km
      from shore.
      *Tables:* the link from sightings to ships; dark ships.
      *Done when:* 530 matched and 57 dark, and each rule has a test built on its real
      case (for example the Rønland turbines, RIX AMETHYST, BANGLAR AGRAGOTI).

## Phase D: Judging ships (every table here can be rebuilt)

- [ ] **9. Heatmap.** Bearing, reach, heatmap, for dark ships and for ships whose AIS
      fell silent. Decide on the three measured improvements.
      *Done when:* the hide-the-AIS test runs as a benchmark and reports its score
      (hackathon version: 14% of the heat within 5 km of the true position).
- [ ] **10. Exposure of places.** How exposed each cable piece is: depth, how many ships
      cross it, anchorages nearby. Depth alone is not enough in Danish waters, because
      nearly all of them are shallow.
      *Done when:* the most exposed pieces can be shown on a map and make sense by eye.
- [ ] **11. Scoring, rethought.** Score = what the ship did × how exposed the place is.
      The points live in the config. George's new features go in here.
      *Done when:* each flag has a test and the top of the ranking is checked by eye.

## Phase E: Showing it

- [ ] **12. API.** A FastAPI server over the database: ships on the visible map, one
      ship with its flags, its track, its heatmap, every ship at slider time `t`, the
      map layers. Score fading and position interpolation happen here, not in the frontend.
      *Done when:* every endpoint answers and the docs page is generated.
- [ ] **13. Frontend.** Map, ship panel, time slider, heatmap, exposed cable pieces.
      *Done when:* the demo ships can be shown from a cold start.

## Phase F: Growing it

- [ ] **14. More days.** AIS for 15 Nov to 14 Dec 2024 is on disk; add the radar scenes.
- [ ] **15. Sentinel-2.** Its own preprocessing and its own detector, feeding the same
      sighting record. Limits: it sees nothing through cloud or at night, it passes at a
      different time of day than Sentinel-1 (so it adds sightings, it does not confirm
      radar ones), and the radar CNN does not work on it. What it adds: colour pictures
      and visible wakes, which give heading and speed.
- [ ] **16. Linking dark ships.** Recognise the same dark ship in two passes.
- [ ] **17. Learned models.** Heading, speed and moving-or-stopped from the wake, then a
      trained path-prediction model (a transformer on years of AIS).

## Throughout

- A test with every step. The hackathon numbers are the first tests: if a step changes
  them, we know why before moving on.
- Tests run automatically on GitHub at every push.
- A README that shows results, not only instructions.

## Why this order

The database setup comes before any code that writes to it, the API before the frontend,
and growth only after the five known days come out right.
