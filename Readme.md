# ER:LC Coordinate Collector

The **ER:LC Coordinate Collector** is a Python tool designed to collect player world coordinates from the ER:LC API.

It is primarily intended for collecting coordinate data that can later be used to **calibrate an ER:LC map** and display players at their correct positions on a map.

---

## Features

* Collects player `X` and `Z` world coordinates.
* Collects the player's postal code.
* Saves collected data to a JSON cache.
* Prevents duplicate positions from being unnecessarily stored.
* Allows you to choose the cache filename.
* Allows you to choose the generated Python output filename.
* Automatically adds `.json` to cache filenames when needed.
* Automatically adds `.py` to output filenames when needed.
* Uses default filenames from `Config.py` when no filename is provided.
* Can continue collecting data in multiple sessions.
* Generates a Python coordinate dataset from the collected data.
* Configuration is separated into `Config.py`.

---

## Requirements

You need:

* Python 3.9 or newer
* An ER:LC API server key
* The `requests` Python package

Install the required package with:

```bash
pip install requests
```

---

## Project Structure

A typical project can look like this:

```text
ERLC-Coordinate-Collector/
│
├── collector.py
├── Config.py
├── erlc_cache.json
└── erlc_cord.py
```

The generated `.json` and `.py` files do not need to exist before running the collector. They will be created automatically when needed.

---

# Configuration

## `Config.py`

All main configuration values are stored in `Config.py`.

This keeps sensitive information and collector settings separate from the main collector script.

Example:

```python
API_URL = "https://api.erlc.gg/v2/server"

SERVER_KEY = "YOUR_SERVER_KEY"

MY_PLAYER = "YourUsername"

CACHE_FILE = "erlc_cache.json"
OUTPUT_FILE = "erlc_cord.py"

COLLECT_TIME = 60
SAMPLE_INTERVAL = 1.0
```

### Configuration options

| Setting           | Description                                      |
| ----------------- | ------------------------------------------------ |
| `API_URL`         | ER:LC API endpoint used by the collector         |
| `SERVER_KEY`      | Your ER:LC server API key                        |
| `MY_PLAYER`       | The player whose coordinates should be collected |
| `CACHE_FILE`      | Default JSON cache filename                      |
| `OUTPUT_FILE`     | Default Python output filename                   |
| `COLLECT_TIME`    | Collection time in seconds for each session      |
| `SAMPLE_INTERVAL` | Time between API requests                        |

For example:

```python
MY_PLAYER = "SpindelLuna"
```

The collector will search the server player list for `SpindelLuna`.

### Security

**Never share your ER:LC server key publicly.**

Do not put your server key in:

* GitHub repositories
* Screenshots
* Public Discord messages
* Public documentation
* Videos or streams

If your server key is accidentally exposed, revoke or rotate it and replace it in `Config.py`.

If you are using Git, consider adding `Config.py` to `.gitignore`.

Example:

```gitignore
Config.py
*.json
__pycache__/
```

---

# How It Works

The collector communicates with the ER:LC API and requests the current server player list.

It requests player information using:

```text
Players=true
```

The collector then searches the returned player list for the username configured in `Config.py`.

The ER:LC API returns player information containing the player's location.

The collector uses the following location values:

```text
LocationX
LocationZ
PostalCode
```

These values are then stored in the cache.

---

# Coordinate Data

A collected point looks like this:

```json
{
    "x": 825.25,
    "z": 2469.987,
    "postal": "202",
    "timestamp": "2026-08-12T17:40:37.714795"
}
```

### `x`

The player's ER:LC world X coordinate.

### `z`

The player's ER:LC world Z coordinate.

### `postal`

The postal code returned by the ER:LC API.

### `timestamp`

The time at which the coordinate was collected.

---

# Starting the Collector

Start the collector with:

```bash
python collector.py
```

The program will first ask:

```text
Start? (yes/no):
```

Enter:

```text
yes
```

to begin.

Enter anything else to exit.

---

# Choosing File Names

After starting, the collector allows you to choose the cache and output filenames.

For example:

```text
Cache File Name: fall_map
Save File Name: fall_coordinates
```

The collector automatically adds the correct file extensions:

```text
fall_map.json
fall_coordinates.py
```

You can also enter the extensions yourself:

```text
Cache File Name: fall_map.json
Save File Name: fall_coordinates.py
```

The result will be the same.

### Leaving the filename empty

If you simply press Enter, the collector uses the default values from `Config.py`.

For example:

```python
CACHE_FILE = "erlc_cache.json"
OUTPUT_FILE = "erlc_cord.py"
```

will result in:

```text
Cache file:  erlc_cache.json
Output file: erlc_cord.py
```

---

# Collecting Coordinates

Once collection starts, move around the ER:LC map.

The collector periodically requests your current position from the API.

Example:

```text
===================================
        COLLECTION STARTED
        Drive around the map...
===================================

X=  825.250 | Z= 2469.987 | Postal= 202 | 55s remaining
X=  917.419 | Z= 2471.345 | Postal= 202 | 48s remaining
X=  714.100 | Z= 2388.795 | Postal= 206 | 44s remaining
```

The collection duration is controlled by:

```python
COLLECT_TIME = 60
```

The interval between API requests is controlled by:

```python
SAMPLE_INTERVAL = 1.0
```

For example, with:

```python
COLLECT_TIME = 60
SAMPLE_INTERVAL = 1.0
```

the collector will run for approximately 60 seconds and request the player's position approximately once per second.

---

# Duplicate Position Protection

The collector does not save the same X/Z position repeatedly.

For example, if the API returns:

```text
X=825.250 Z=2469.987
X=825.250 Z=2469.987
X=825.250 Z=2469.987
```

only the first occurrence is saved.

Once the player moves:

```text
X=825.250 Z=2469.987
X=830.100 Z=2460.500
```

the new position is saved.

This prevents the cache from being filled with unnecessary duplicate points while the player is standing still.

---

# Multiple Collection Sessions

The collector can continue collecting after the first collection session.

After each session, it asks:

```text
Are you finished? (yes/no):
```

If you enter:

```text
yes
```

the collector finishes collecting.

If you enter:

```text
no
```

another collection session begins.

This makes it possible to cover different areas of the map without restarting the program.

For example:

```text
Session 1 → Northern area
Session 2 → Eastern area
Session 3 → Southern area
Session 4 → Western area
```

All collected points are stored in the same cache.

---

# Cache File

The JSON cache contains the collected coordinate information.

Example:

```json
[
    {
        "x": 825.25,
        "z": 2469.987,
        "postal": "202",
        "timestamp": "2026-08-12T17:40:37.714795"
    },
    {
        "x": 917.419,
        "z": 2471.345,
        "postal": "202",
        "timestamp": "2026-08-12T17:40:44.003539"
    }
]
```

The cache is automatically saved during collection.

This means that if the collector stops unexpectedly, the points that were already saved remain in the cache.

The cache also allows you to continue collecting from previously collected data.

---

# Generated Coordinate Dataset

When you finish collecting, the collector creates the Python output file selected earlier.

For example:

```python
erlc_cords = [
    (825.25, 2469.987),
    (917.419, 2471.345),
    (714.1, 2388.795),
    (635.312, 2266.818),
]
```

The generated file contains only unique X/Z coordinate pairs.

The postal codes and timestamps remain available in the JSON cache.

This makes the generated Python file useful as a lightweight coordinate dataset for other Python programs.

---

# Using the Generated Dataset

The generated coordinate file can be imported into another Python application.

For example:

```python
from erlc_cord import erlc_cords

for x, z in erlc_cords:
    print(x, z)
```

This will allow another application to work directly with the collected ER:LC world coordinates.

---

# Why Collect Coordinates?

The main purpose of the collector is **ER:LC map calibration**.

The collected coordinates can later be matched against an ER:LC map image.

The intended process is:

```text
ER:LC World Coordinates
        │
        │ X / Z
        ▼
Coordinate Dataset
        │
        ▼
Map Calibration
        │
        ▼
Map Pixel Coordinates
        │
        ▼
Player Marker
```

For example, the calibration system could eventually convert:

```text
X = 825.25
Z = 2469.987
```

into:

```text
Map X = 1234
Map Y = 567
```

The player could then be displayed at that location on the map.

---

# Getting Good Map Coverage

For map calibration, it is recommended to collect coordinates across as much of the map as possible.

Try to travel through:

* Different postal areas
* Major roads
* Northern areas
* Southern areas
* Eastern areas
* Western areas
* Areas near the center of the map

A good dataset should contain points spread across the map:

```text
       ●──────────────●
       │              │
       │    ●         │
       │         ●    │
       │              │
       ●──────●───────●
```

A dataset where all points are concentrated in one small area is less useful for map calibration.

The more evenly distributed the points are, the better the calibration can become.

---

# ER:LC Coordinate System

The collector stores the coordinates exactly as provided by the ER:LC API.

The ER:LC coordinate system uses `0,0` as the center/reference point.

The general coordinate directions are:

```text
        Z-
         ↑
         │
X- ←──── 0,0 ────→ X+
         │
         ↓
        Z+
```

The collector does **not** convert the coordinates while collecting them.

The original X/Z values are intentionally preserved so that a separate map calibration system can convert them into map pixel coordinates later.

---

# Recommended Workflow

A typical workflow is:

```text
1. Configure Config.py
        ↓
2. Start the collector
        ↓
3. Choose a cache filename
        ↓
4. Choose an output filename
        ↓
5. Join ER:LC
        ↓
6. Drive around the map
        ↓
7. Collect coordinates
        ↓
8. Repeat for other areas
        ↓
9. Finish collection
        ↓
10. Use the generated dataset for map calibration
        ↓
11. Use the calibration for live player tracking
```

---

# Future Use

The collected coordinate data is intended to be the foundation for a live ER:LC map system.

The planned architecture is:

```text
                    ER:LC API
                        │
                        ▼
                  Player X / Z
                        │
                        ▼
                 World → Map
                  conversion
                        │
                        ▼
                 ER:LC Map Image
                        │
             ┌──────────┼──────────┐
             ▼          ▼          ▼
           Player     Player     Player
           Marker     Marker     Marker
```

This can eventually be integrated into a web interface or a Discord/Guardex system to display live player locations.

---

# Troubleshooting

## `requests` is not installed

If you receive an error about the `requests` module, install it with:

```bash
pip install requests
```

---

## The player cannot be found

Make sure the username in `Config.py` exactly matches your ER:LC username.

Example:

```python
MY_PLAYER = "YourUsername"
```

The collector compares usernames without considering capitalization.

---

## No coordinates are being saved

Check that:

1. Your ER:LC server key is correct.
2. The API URL is correct.
3. Your configured player is currently in the server.
4. `Players=true` is being accepted by the API.
5. Your player has a valid location returned by the API.

---

## The cache already contains points

This is expected.

The collector loads the existing cache and continues adding new points to it.

You can delete the cache file if you want to start a completely new dataset.

---

# Security

Your ER:LC server key is sensitive information.

Never commit your server key to a public GitHub repository or include it in public screenshots, documentation, videos, or Discord messages.

Keep the key inside:

```text
Config.py
```

For public Git repositories, add:

```gitignore
Config.py
*.json
__pycache__/
```

to your `.gitignore`.

---

## License

Copyright © GamingPerfect.

All rights reserved.
