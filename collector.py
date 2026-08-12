import json
import os
import time
from datetime import datetime
import requests
from Config import *


# ---------------------------------------------------------
# GET MY POSITION
# ---------------------------------------------------------

def get_my_position():
    response = requests.get(
        API_URL,
        headers={
            "server-key": SERVER_KEY
        },
        params={
            "Players": "true"
        },
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    for player in data.get("Players", []):
        player_name = player.get("Player", "")

        # The API returns the player as "PlayerName:Id"
        username = player_name.split(":")[0]

        if username.lower() == MY_PLAYER.lower():

            location = player.get("Location", {})

            return {
                "x": location.get("LocationX"),
                "z": location.get("LocationZ"),
                "postal": location.get("PostalCode"),
                "street": location.get("StreetName"),
                "building": location.get("BuildingNumber")
            }

    return None


# ---------------------------------------------------------
# CACHE
# ---------------------------------------------------------

def load_cache(cache_file):
    if not os.path.exists(cache_file):
        return []

    try:
        with open(cache_file, "r", encoding="utf-8") as f:
            return json.load(f)

    except (json.JSONDecodeError, OSError):
        return []


def save_cache(data, cache_file):
    with open(cache_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


# ---------------------------------------------------------
# COLLECT DATA
# ---------------------------------------------------------

def collect_for_30_seconds(data, cache_file_name):
    start_time = time.time()
    last_position = None

    print()
    print("===================================")
    print("        COLLECTION STARTED")
    print("        Drive around the map...")
    print("===================================")
    print()

    while time.time() - start_time < COLLECT_TIME:

        try:
            position = get_my_position()

            if position is None:
                print("[WARNING] Player could not be found.")
                time.sleep(SAMPLE_INTERVAL)
                continue

            x = round(float(position["x"]), 3)
            z = round(float(position["z"]), 3)
            postal = str(position.get("postal", ""))

            # Prevent saving the same position repeatedly
            current_position = (x, z)

            if current_position != last_position:

                point = {
                    "x": x,
                    "z": z,
                    "postal": postal,
                    "timestamp": datetime.now().isoformat()
                }

                data.append(point)
                save_cache(data, cache_file_name)

                last_position = current_position

                elapsed = int(time.time() - start_time)
                remaining = max(0, COLLECT_TIME - elapsed)

                print(
                    f"X={x:9.3f} | "
                    f"Z={z:9.3f} | "
                    f"Postal={postal:4} | "
                    f"{remaining}s remaining"
                )

        except Exception as e:
            print(f"[ERROR] Could not retrieve player position: {e}")

        time.sleep(SAMPLE_INTERVAL)


# ---------------------------------------------------------
# CREATE ERLC_CORDS.PY
# ---------------------------------------------------------

def create_output(data, file_name):

    # Only X/Z coordinates for the coordinate dataset
    cords = []

    for point in data:
        cord = (
            point["x"],
            point["z"]
        )

        if cord not in cords:
            cords.append(cord)

    with open(file_name, "w", encoding="utf-8") as f:

        f.write("# Automatically generated ER:LC coordinate dataset\n")
        f.write("# Used for map calibration\n\n")

        f.write("erlc_cords = [\n")

        for x, z in cords:
            f.write(f"    ({x}, {z}),\n")

        f.write("]\n")

    return cords


# ---------------------------------------------------------
# MAIN
# ---------------------------------------------------------

def main():

    print()
    print("===================================")
    print("       ER:LC COORD COLLECTOR")
    print("       GamingPerfect all rights reserved")
    print("===================================")
    print()

    start = input("Start? (yes/no): ").strip().lower()

    if start != "yes":
        print("Exiting.")
        return

    print()
    print("Enter a filename without the file extension if you want.")
    print("Example: erlc_cache or erlc_cache.json")
    print()

    # -----------------------------------------
    # CACHE FILE NAME
    # -----------------------------------------

    cache_file = input("Cache File Name: ").strip()

    if not cache_file:
        cache_file_name = CACHE_FILE

    elif cache_file.lower().endswith(".json"):
        cache_file_name = cache_file

    else:
        cache_file_name = cache_file + ".json"

    # -----------------------------------------
    # OUTPUT FILE NAME
    # -----------------------------------------

    print()
    print("Enter a filename without the file extension if you want.")
    print("Example: erlc_cord or erlc_cord.py")
    print()

    save_file = input("Save File Name: ").strip()

    if not save_file:
        save_file_name = OUTPUT_FILE

    elif save_file.lower().endswith(".py"):
        save_file_name = save_file

    else:
        save_file_name = save_file + ".py"

    print()
    print("-----------------------------------")
    print(f"Cache file:  {cache_file_name}")
    print(f"Output file: {save_file_name}")
    print("-----------------------------------")
    print()

    # -----------------------------------------
    # LOAD CACHE
    # -----------------------------------------

    data = load_cache(cache_file_name)

    if data:
        print(f"Cache found: {len(data)} points.")
    else:
        print("No existing cache found.")

    print()

    while True:

        collect_for_30_seconds(data, cache_file_name)

        print()
        print("-----------------------------------")
        print(f"Total collected points: {len(data)}")
        print("-----------------------------------")
        print()

        done = input("Are you finished? (yes/no): ").strip().lower()

        if done == "yes":
            break

        print()
        print("Continuing collection for another session...")
        print()

    print()
    print(f"Creating {save_file_name}...")

    cords = create_output(data, save_file_name)

    print()
    print("===================================")
    print("              DONE!")
    print("===================================")
    print()
    print(f"Points in cache:    {len(data)}")
    print(f"Unique coordinates: {len(cords)}")
    print(f"Output:             {save_file_name}")
    print(f"Cache:              {cache_file_name}")
    print()


if __name__ == "__main__":
    main()