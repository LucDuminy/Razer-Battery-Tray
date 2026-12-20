import time, hid

VID = 0x1532
PID = 0xEA
CONTROL_INTERFACE = 3
TXN = 0X1F

def build_packet(cmd_class, cmd_id, data_size=0x02):
    buf = bytearray(91)
    buf[2] = TXN
    buf[6] = data_size
    buf[7] = cmd_class
    buf[8] = cmd_id
    
    crc = 0
    for i in range(3, 89):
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
            time.sleep(0.1) # pause to let the mouse respond
            resp = h.get_feature_report(0, 91)
            if resp[1] == 2:               # status 2 = success
                return resp
        except Exception:
            pass
        time.sleep(0.2)                    # pause before retrying
    return None