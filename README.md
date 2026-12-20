# Razer Battery Tray
![alt text](app_preview.png)

A lightweight Windows tray app that shows a Razer Basilisk V4 HyperSpeed's
battery level as an icon, without needing Razer Synapse.

## Features
- Live battery percentage in the system tray
- Colour changes: green, orange (<=30%), red (<=15%), grey (no reading)
- Polls every 2 minutes, redraws only when the value changes
- Right-click menu: Refresh now / Quit

## How it works
The wireless dongle (VID 0x1532, PID 0x00EA) exposes several HID interfaces.
Interface 3 accepts Razer's 90-byte feature reports. The app sends a
"get battery" request (command class 0x07, ID 0x80), validates the XOR
checksum format, and scales the 0-255 reply to a percentage. The tray icon
is drawn with Pillow and displayed with pystray.

## Setup
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    pythonw main.py

## Limitations
Tested only on the Basilisk V4 HyperSpeed with its wireless dongle, on
Windows 11.

Other Razer devices may use different IDs or interfaces.
Not affiliated with Razer.

From my testing the mouse is not picked up when plugged in and charging, the mouse stops using the dongle when plugged in.