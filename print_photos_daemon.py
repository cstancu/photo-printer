"""
Photo Printer Daemon

Prints 24 JPEG images to a network printer (one per hour, in natural filename order), plus a daily special image at 23:58.

Requirements:
- A folder containing exactly 24 JPEG files (.jpeg/.jpg).
- The special daily image file (see WELCOME_IMAGE below), in the same directory as this script.

Configuration (edit near the top of the script):
- PHOTOS_FOLDER: Path to folder of the 24 images
- WELCOME_IMAGE: Filename (in script directory) to print at 23:58 each day
- PRINTER_NAME: Your network/CUPS printer's name (recognized by 'lpr')

Usage:
- Place this script and your special daily image together.
- Edit configuration variables as needed.
- Run with Python 3. See README.md for more info.
"""

import os
import time
import subprocess
import re
from datetime import datetime, timedelta

PHOTOS_FOLDER = '24-piece-sequence'             # Change to your folder path.
WELCOME_IMAGE = 'welcome-to-the-machine.jpg'    # Change to your special daily JPEG
PRINTER_NAME = 'TS9500'                         # Change to your printer name.

def log(message):
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {message}")

def natural_sort_key(s):
    """
    Generate a key for human-friendly (natural) sorting.

    Natural order means sorting strings in the order a human would expect, especially for numbers:
    For example, "10.jpg" should appear after "2.jpg", not between "1.jpg" and "2.jpg" as in simple alphabetical order.

    This function splits the string into alternating parts of digits (converted to integers)
    and non-digits, so that numeric parts sort numerically instead of lexically.

    Examples:
      - ["1.jpg", "2.jpg", "10.jpg"] sorts as ["1.jpg", "2.jpg", "10.jpg"]
      - ["img2.jpeg", "img10.jpeg", "img1.jpeg"] sorts as ["img1.jpeg", "img2.jpeg", "img10.jpeg"]
    """
    return [int(text) if text.isdigit() else text.lower() for text in re.split(r'(\d+)', s)]

def get_jpeg_files(folder):
    files = [f for f in os.listdir(folder) if f.lower().endswith('.jpg') or f.lower().endswith('.jpeg')]
    return sorted(files, key=natural_sort_key)

def check_enough_files():
    """Wait until there are exactly 24 JPEG files available in the configured photo folder."""
    while True:
        files = get_jpeg_files(PHOTOS_FOLDER)
        if len(files) == 24:
            return files
        log(f"Found {len(files)} JPEG files. Exactly 24 are required.")
        log("Waiting until there are exactly 24 files... Retrying in 60 seconds.")
        time.sleep(60)

def print_plan(files):
    log("Printing plan for the next 24 hours:")
    log("Each photo below will be printed in sorted order at the top of the corresponding hour:")
    for h in range(1, 25):
        print(f"\tHour {h:02d}:00 -> {os.path.join(PHOTOS_FOLDER, files[h-1])}")
    log("The welcome photo will be printed at 23:58:")
    print(f"\tHour 23:58 -> {WELCOME_IMAGE}")

def maybe_print_daily_special(now, last_welcome_day):
    """Print the special daily image at 23:58 if not already printed today."""
    if now.hour == 23 and now.minute == 58:
        today_str = now.strftime("%Y-%m-%d")
        if last_welcome_day != today_str:
            welcome_path = os.path.join(os.path.dirname(__file__), WELCOME_IMAGE)
            if os.path.exists(welcome_path):
                log(f"Printing special '{WELCOME_IMAGE}' for 23:58")
                print_file(welcome_path)
            else:
                log(f"File '{WELCOME_IMAGE}' not found for 23:58 print.")
            return today_str
        else:
            log(f"Already printed '{WELCOME_IMAGE}' for today.")
    return last_welcome_day

def print_file(filepath):
    try:
        # Command: lpr -P <printer> <filepath>
        subprocess.run(['lpr', '-P', PRINTER_NAME, filepath], check=True, capture_output=True)
        relpath = os.path.relpath(filepath, os.path.dirname(__file__))
        log(f"Printed {relpath} to {PRINTER_NAME}")
    except subprocess.CalledProcessError as e:
        log(f"Failed to print {filepath}: {e.stderr.decode().strip()}")

def main():
    # Ensure there are exactly 24 files before starting main loop
    files = check_enough_files()
    print_plan(files)
    last_welcome_day = None
    last_hour = None
    while True:
        files = get_jpeg_files(PHOTOS_FOLDER)
        now = datetime.now()
        hour = now.hour
        minute = now.minute

        # Try special daily print every minute
        last_welcome_day = maybe_print_daily_special(now, last_welcome_day)

        # Print the hourly photo at the top of each hour, but only once per hour
        if minute == 0 and last_hour != hour:
            # Select the photo index based on the current hour.
            # For example: 01:00 → 0, ..., 23:00 → 22, 24:00 → 23
            photo_idx = (hour - 1) % 24
            photo_name = files[photo_idx]
            photo_path = os.path.join(PHOTOS_FOLDER, photo_name)
            log(f"Printing file #{photo_idx+1}: {photo_name}")
            print_file(photo_path)
            last_hour = hour
        else:
            # Log waiting for next print
            next_hour = (now + timedelta(hours=1)).replace(minute=0, second=0, microsecond=0)
            wait_sec = int((next_hour - now).total_seconds())
            wait_min = wait_sec // 60
            wait_remain = wait_sec % 60
            log(f"Waiting for next print at {next_hour.strftime('%H:%M')}. Time left: {wait_min} min {wait_remain} sec.")

        # Sleep until the start of the next minute.
        now = datetime.now()
        seconds_to_next_minute = 60 - now.second
        time.sleep(seconds_to_next_minute)

if __name__ == "__main__":
    log(f"Starting photo print daemon with folder: {PHOTOS_FOLDER} and welcome image: {WELCOME_IMAGE}")
    log(f"Using printer: {PRINTER_NAME}")
    log("Press Ctrl+C to stop the program at any time.")
    try:
        main()
    except KeyboardInterrupt:
        log('Stopping photo print daemon due to user interrupt (Ctrl+C). Hasta la vista, baby!')
