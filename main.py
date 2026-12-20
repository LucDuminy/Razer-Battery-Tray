import hid
import time

VID = 0x1532
PID = 0xEA


def build_packet(txn, cmd_class, cmd_id, data_size):
    buf = bytearray(91)
    buf[2] = txn
    buf[6] = data_size
    buf[7] = cmd_class
    buf[8] = cmd_id

    crc = 0
    for i in range(3, 89):
        crc ^= buf[i]
    buf[89] = crc
    return bytes(buf)


for n, d in enumerate(hid.enumerate(VID, PID)):
    label = f"entry {n}: interface {d['interface_number']}, usage {d['usage_page']:#x}/{d['usage']:#x}"
    h = hid.device()
    try:
        h.open_path(d["path"])
    except Exception as e:
        print(label, "-> open failed:", e)
        continue

    for txn in (0x1F, 0x3F, 0xFF):
        try:
            h.send_feature_report(build_packet(txn, 0x07, 0x80, 0x02))
            time.sleep(0.1)
            resp = h.get_feature_report(0, 91)
            print(label, f"txn={txn:#04x} -> status={resp[1]}, "
                  f"resp[9]={resp[9]}, resp[10]={resp[10]}")
        except Exception as e:
            print(label, f"txn={txn:#04x} -> error:", e)

    h.close()