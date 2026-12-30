"""Create a non-bootable FAT12 teaching image in local/, never a drive/device."""
import hashlib
from pathlib import Path
import struct


FILES = {
    b"CASE    TXT": b"Fictional case 42.\r\n",
    b"NOTE    TXT": b"Nothing was executed. This is a teaching image.\r\n",
}
SECTOR = 512
ROOT_START = 19 * SECTOR
DATA_START = 33 * SECTOR


def build_image():
    image = bytearray(2880 * SECTOR)
    # A conventional BPB, with zero boot code. This file is not for booting.
    image[:11] = b"\xeb\x3c\x90TRAINING"
    struct.pack_into("<HBHBHHBHHHII", image, 11, 512, 1, 1, 2, 224, 2880, 0xF0, 9, 18, 2, 0, 0)
    image[38] = 0x29
    struct.pack_into("<I", image, 39, 42)
    image[43:54] = b"TRAINING   "
    image[54:62] = b"FAT12   "
    image[510:512] = b"\x55\xaa"
    for start in (SECTOR, 10 * SECTOR):
        image[start:start+6] = b"\xf0\xff\xff\xff\xff\xff"
    # Create two independent single-cluster files. Fixed valid FAT date: 2026-04-01.
    date = ((2026-1980) << 9) | (4 << 5) | 1
    for i, (name, payload) in enumerate(FILES.items()):
        offset = ROOT_START + 32*i
        image[offset:offset+11] = name
        image[offset+11] = 0x20
        struct.pack_into("<HHH", image, offset+14, 0, date, date)
        struct.pack_into("<HHHI", image, offset+22, 0, date, i+2, len(payload))
        start = DATA_START + i*SECTOR
        image[start:start+len(payload)] = payload
    return bytes(image)


def main():
    root = Path(__file__).resolve().parents[2]
    target = root / "local" / "advanced-demo.img"
    target.parent.mkdir(exist_ok=True)
    payload = build_image()
    with target.open("xb") as f:
        f.write(payload)
    print(target, hashlib.sha256(payload).hexdigest())
    for name, value in FILES.items():
        print(name.decode(), len(value), hashlib.sha256(value).hexdigest())


if __name__ == "__main__":
    main()
