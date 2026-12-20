buf = bytearray(91)
buf[2] = 0x1f
buf[6] = 0x02
buf[7] = 0x07
buf[8] = 0x80

crc = 0

for i in range(3, 89):
    crc ^= buf[i]
    
buf[89] = crc
print(buf.hex())