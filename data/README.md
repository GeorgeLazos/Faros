# Data

Nothing in this folder is committed except this file. Git ignores the rest.

```
data/
  raw/             exactly as downloaded, never changed
    ais/           daily AIS files
    sentinel1/     radar scenes, kept zipped (about 1.7 GB each)
    layers/        cables, pipelines, depth, coastline, ports, protected areas
  processed/       everything Faros makes; can be deleted and rebuilt from raw/
    scenes/        preprocessed radar images (up to 2.5 GB per scene)
    pictures/      the radar picture of each ship
    faros.sqlite   the database
  models/          the detection model's code and weights, downloaded separately
```

Two rules:

- **Raw is never edited.** If a result looks wrong, the input is known to be untouched.
- **Processed is disposable.** It can be wiped at any time and rebuilt.

Where each source comes from is listed under "Data sources" in the main README.
The paths to these folders are set in `config/denmark.toml`.
