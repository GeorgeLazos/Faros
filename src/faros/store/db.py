"""Opens the database and creates its tables.

SQLite for now: one file, no setup. Every step reads and writes through this file,
so moving to another database later changes one place.

Two kinds of table:
  core      facts that stay fixed: ships, positions, stops, silences, scenes,
            sightings, lines
  derived   results that can be dropped and rebuilt: heatmaps, exposure, flags, scores

The tables themselves are described one per file in tables/. Each step adds its own.

New. Plan step 2. Not written yet.
"""
