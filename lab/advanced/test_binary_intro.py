import struct
import unittest
from advanced.binary_intro import inspect


def pe_header():
    # Header-only synthetic fixture, no instructions or executable sections.
    b = bytearray(64 + 24 + 112)
    b[:2] = b"MZ"
    struct.pack_into("<I", b, 60, 64)
    b[64:68] = b"PE\0\0"
    struct.pack_into("<HH", b, 68, 0x8664, 0)
    struct.pack_into("<H", b, 84, 112)
    struct.pack_into("<H", b, 88, 0x20B)
    return b


def elf_header():
    b = bytearray(64)
    b[:7] = b"\x7fELF\x02\x01\x01"
    struct.pack_into("<HI", b, 18, 62, 1)
    struct.pack_into("<H", b, 52, 64)
    return b


class BinaryHeader(unittest.TestCase):
    def test_pe(self):
        h = inspect(pe_header())
        self.assertEqual((h.format, h.machine, h.bits, h.table_entries), ("PE32+", 0x8664, 64, 0))

    def test_elf(self):
        h = inspect(elf_header())
        self.assertEqual((h.format, h.machine, h.bits), ("ELF64", 62, 64))

    def test_unrecognized(self):
        with self.assertRaises(ValueError):
            inspect(b"training text")

    def test_truncated_pe(self):
        with self.assertRaises(ValueError):
            inspect(pe_header()[:-1])

    def test_truncated_elf(self):
        with self.assertRaises(ValueError):
            inspect(elf_header()[:-1])

    def test_pe_offset(self):
        b = pe_header()
        struct.pack_into("<I", b, 60, 0xfffffff0)
        with self.assertRaises(ValueError):
            inspect(b)

    def test_elf_endianness(self):
        b = elf_header()
        b[5] = 2
        with self.assertRaises(ValueError):
            inspect(b)

    def test_elf_program_header_bounds(self):
        b = elf_header()
        struct.pack_into("<Q", b, 32, 64)
        struct.pack_into("<HH", b, 54, 56, 2)
        with self.assertRaises(ValueError):
            inspect(b)

    def test_pe_section_bounds(self):
        b = pe_header()
        struct.pack_into("<H", b, 70, 1)
        with self.assertRaises(ValueError):
            inspect(b)

    def test_elf_extended(self):
        b = elf_header()
        struct.pack_into("<H", b, 56, 0xffff)
        with self.assertRaises(ValueError):
            inspect(b)
