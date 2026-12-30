"""Inspect a bounded PE32+/ELF64 little-endian header, never load or execute it.

This is a deliberately limited teaching reader, not a full executable validator.
"""
from dataclasses import dataclass
from pathlib import Path
import struct
import argparse

LIMIT = 16 * 1024 * 1024


@dataclass(frozen=True)
class Header:
    format: str
    machine: int
    bits: int
    table_entries: int


def inspect(data: bytes) -> Header:
    """Read only the small header subset used by the training exercises."""
    if len(data) > LIMIT:
        raise ValueError("training size limit")
    if data.startswith(b"MZ"):
        if len(data) < 64:
            raise ValueError("truncated DOS header")
        offset = struct.unpack_from("<I", data, 60)[0]
        if offset < 64 or offset + 24 > len(data) or data[offset:offset+4] != b"PE\0\0":
            raise ValueError("missing or invalid PE header")
        machine, sections = struct.unpack_from("<HH", data, offset+4)
        opt_size = struct.unpack_from("<H", data, offset+20)[0]
        start = offset + 24
        if opt_size < 112 or start + opt_size + sections * 40 > len(data):
            raise ValueError("truncated PE optional header or section table")
        if struct.unpack_from("<H", data, start)[0] != 0x20B:
            raise ValueError("only PE32+ is supported")
        return Header("PE32+", machine, 64, sections)
    if data.startswith(b"\x7fELF"):
        if len(data) < 64 or data[4:7] != b"\x02\x01\x01":
            raise ValueError("only complete ELF64 little-endian headers are supported")
        machine = struct.unpack_from("<H", data, 18)[0]
        version = struct.unpack_from("<I", data, 20)[0]
        phoff, shoff = struct.unpack_from("<QQ", data, 32)
        ehsize, phsize, phnum, shsize, shnum, shstr = struct.unpack_from("<HHHHHH", data, 52)
        if version != 1 or ehsize != 64:
            raise ValueError("unsupported ELF header")
        if phnum == 0xffff or (shnum == 0 and shoff != 0) or shstr == 0xffff:
            raise ValueError("extended numbering is outside this lab")
        if phnum and (phsize != 56 or phoff < 64 or phoff + phsize * phnum > len(data)):
            raise ValueError("invalid program header table")
        if shnum and (shsize != 64 or shoff < 64 or shoff + shsize * shnum > len(data)):
            raise ValueError("invalid section header table")
        return Header("ELF64", machine, 64, phnum)
    raise ValueError("unrecognized format")


def main():
    parser = argparse.ArgumentParser(description="Read a header of your own benign binary")
    parser.add_argument("own_binary", type=Path)
    args = parser.parse_args()
    if not args.own_binary.is_file():
        parser.error("expected a regular file")
    with args.own_binary.open("rb") as f:
        payload = f.read(LIMIT + 1)
    try:
        print(inspect(payload))
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
