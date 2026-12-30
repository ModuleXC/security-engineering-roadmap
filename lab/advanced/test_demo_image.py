import struct
import unittest
from advanced.make_demo_image import build_image, FILES


class TeachingImage(unittest.TestCase):
    def test_bpb_and_fat_mirrors(self):
        img = build_image()
        self.assertEqual(len(img), 1474560)
        self.assertEqual(img[510:512], b"\x55\xaa")
        self.assertEqual(struct.unpack_from("<H", img, 11)[0], 512)
        self.assertEqual(img[512:512+4608], img[5120:5120+4608])
        self.assertEqual(img[512:518], b"\xf0\xff\xff\xff\xff\xff")

    def test_independent_root_and_clusters(self):
        img = build_image()
        # Compute offsets from BPB rather than using generator constants.
        sector, cluster_size, reserved, fats, entries = struct.unpack_from("<HBHBH", img, 11)
        sectors_per_fat = struct.unpack_from("<H", img, 22)[0]
        root = (reserved + fats * sectors_per_fat) * sector
        data = root + ((entries * 32 + sector - 1)//sector)*sector
        for index, (name, expected) in enumerate(FILES.items()):
            off = root + index*32
            self.assertEqual(img[off:off+11], name)
            cluster, count = struct.unpack_from("<HI", img, off+26)
            start = data + (cluster-2)*sector*cluster_size
            self.assertEqual(img[start:start+count], expected)
        self.assertEqual(img[root+64], 0)
