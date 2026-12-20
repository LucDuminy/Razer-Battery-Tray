import hid
import time

VID = 0x1532
PID = 0xEA
CONTROL_INTERFACE = 3      # the entry that answered with status 2
TXN = 0x1F                 # the transaction ID, may vary on other devices( default worked on my laptop)


def build_packet(cmd_class, cmd_id, data_size=0x02):
    buf = bytearray(91)    # [0] = report ID, then 90 bytes
    buf[2] = TXN
    buf[6] = data_size
    buf[7] = cmd_class
    buf[8] = cmd_id

    crc = 0
    for i in range(3, 89):         # checksum = XOR of positions 3-88
        crc ^= buf[i]
    buf[89] = crc
    return bytes(buf)


def open_control():
    """Return an open device on the control interface, or None."""
    for d in hid.enumerate(VID, PID):
        if d["interface_number"] == CONTROL_INTERFACE:
            h = hid.device()
            try:
                h.open_path(d["path"])
                return h
            except Exception:
                return None
    return None


def query(h, cmd_class, cmd_id, retries=3):
    """Send a command and return the reply, or None if it never succeeds."""
    for _ in range(retries):
        try:
            h.send_feature_report(build_packet(cmd_class, cmd_id))
            time.sleep(0.1)     # pause so mouse can respond
            resp = h.get_feature_report(0, 91)
            if resp[1] == 2:               # status 2 = success
                return resp
        except Exception:
            pass
        time.sleep(0.2)                    # pause before retrying
    return None


def get_battery(h):
    resp = query(h, 0x07, 0x80)
    if resp is None:
        return None
    return round(resp[10] / 255 * 100)



if __name__ == "__main__":
    h = open_control()
    if h is None:
        print("Dongle not found or could not be opened")
    else:
        try:
            battery = get_battery(h)
            if battery is None:
                print("No reading (mouse may be asleep, wiggle it)")
            else:

                print(f"Battery: {battery}% ")
        finally:
            h.close()