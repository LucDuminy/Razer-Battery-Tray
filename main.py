import pystray
import razer
from icon import make_icon


def read_battery():
    """Open the dongle, read the battery, close it. Returns percent or None."""
    h = razer.open_control()
    if h is None:
        return None
    try:
        return razer.get_battery(h)
    finally:
        h.close()


import threading

POLL_SECONDS = 120
stop = threading.Event()
last = {"percent": "unset"}       # a value no real reading can equal


def update(tray, force=False):
    percent = read_battery()
    if percent == last["percent"] and not force:
        return                    # nothing changed, so skip the redraw
    last["percent"] = percent
    tray.icon = make_icon(percent)
    tray.title = "Basilisk V4: no reading" if percent is None else f"Basilisk V4: {percent}%"


def worker(tray):
    while not stop.is_set():
        update(tray)
        stop.wait(POLL_SECONDS)   # sleeps with zero CPU; wakes early on Quit


def on_refresh(tray, item):
    update(tray, force=True)


def on_quit(tray, item):
    stop.set()
    tray.stop()


tray = pystray.Icon(
    "razer_battery",
    make_icon(None),
    "Basilisk V4",
    menu=pystray.Menu(
        pystray.MenuItem("Refresh now", on_refresh),
        pystray.MenuItem("Quit", on_quit),
    ),
)

threading.Thread(target=worker, args=(tray,), daemon=True).start()
tray.run()