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


def update(tray):
    percent = read_battery()
    tray.icon = make_icon(percent)
    tray.title = "Basilisk V4: no reading" if percent is None else f"Basilisk V4: {percent}%"


def on_refresh(tray, item):
    update(tray)


def on_quit(tray, item):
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

update(tray)   # take one reading before showing the icon
tray.run()     # blocks until Quit is clicked