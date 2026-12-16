import json
from pathlib import Path
import struct
import tempfile
import unittest
import zlib

from scripts.compare_visual_captures import compare, decode_png


def paeth(a, b, c):
    p = a + b - c
    pa, pb, pc = abs(p-a), abs(p-b), abs(p-c)
    return a if pa <= pb and pa <= pc else (b if pb <= pc else c)


def encode_row(row, previous, bpp, kind):
    result = bytearray()
    for i, value in enumerate(row):
        left = row[i-bpp] if i >= bpp else 0
        up = previous[i]
        upper_left = previous[i-bpp] if i >= bpp else 0
        predictor = (0 if kind == 0 else left if kind == 1 else up if kind == 2
                     else (left+up)//2 if kind == 3 else paeth(left, up, upper_left))
        result.append((value-predictor) & 255)
    return bytes(result)


def png_rgba(rows, filters=None):
    height, width = len(rows), len(rows[0])
    previous = bytes(width * 4)
    scanlines = bytearray()
    filters = filters or [0] * height
    for row, kind in zip(rows, filters):
        raw = bytes(channel for pixel in row for channel in pixel)
        scanlines.append(kind)
        scanlines.extend(encode_row(raw, previous, 4, kind))
        previous = raw

    def chunk(tag, payload):
        return (struct.pack(">I", len(payload)) + tag + payload
                + struct.pack(">I", zlib.crc32(tag + payload)))
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes(scanlines)))
            + chunk(b"IEND", b""))


class VisualCaptureComparison(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.ref = self.root / "ref.png"
        self.cap = self.root / "cap.png"
        self.rows = [[(10, 20, 30, 255), (40, 50, 60, 255)],
                     [(70, 80, 90, 255), (100, 110, 120, 255)]]
        self.ref.write_bytes(png_rgba(self.rows))
        self.cap.write_bytes(png_rgba(self.rows))

    def test_identical_images_are_zero_drift(self):
        report = compare(self.ref, self.cap)
        self.assertTrue(report["metrics"]["identical"])
        self.assertEqual(report["metrics"]["changed_pixel_ratio"], 0)
        self.assertEqual(report["verdict"], "measured_only")

    def test_all_png_filters_decode(self):
        encoded = self.root / "filters.png"
        encoded.write_bytes(png_rgba(self.rows + self.rows + self.rows[:1], [0, 1, 2, 3, 4]))
        width, height, rgba, _ = decode_png(encoded)
        self.assertEqual((width, height), (2, 5))
        self.assertEqual(rgba[:8], bytes(self.rows[0][0] + self.rows[0][1]))

    def test_drift_metrics_and_heatmap(self):
        changed = [[(255, 20, 30, 255), self.rows[0][1]], self.rows[1]]
        self.cap.write_bytes(png_rgba(changed))
        heatmap = self.root / "out" / "heatmap.png"
        report = compare(self.ref, self.cap, pixel_threshold=8, diff_output=heatmap)
        self.assertEqual(report["metrics"]["changed_pixels"], 1)
        self.assertEqual(report["metrics"]["changed_pixel_ratio"], 0.25)
        self.assertEqual(report["metrics"]["max_pixel_error"], 245)
        self.assertTrue(heatmap.is_file())
        self.assertTrue(decode_png(heatmap)[2])

    def test_explicit_threshold_pass_and_fail(self):
        changed = [[(255, 20, 30, 255), self.rows[0][1]], self.rows[1]]
        self.cap.write_bytes(png_rgba(changed))
        passed = compare(self.ref, self.cap, max_changed_pixel_ratio=0.5)
        failed = compare(self.ref, self.cap, max_changed_pixel_ratio=0.1)
        self.assertEqual(passed["verdict"], "within_threshold")
        self.assertEqual(failed["verdict"], "exceeds_threshold")

    def test_dimension_mismatch_rejected(self):
        self.cap.write_bytes(png_rgba([[(0, 0, 0, 255)]]))
        with self.assertRaisesRegex(ValueError, "dimensions differ"):
            compare(self.ref, self.cap)

    def test_corrupt_crc_rejected(self):
        data = bytearray(self.ref.read_bytes())
        data[29] ^= 1
        self.cap.write_bytes(data)
        with self.assertRaisesRegex(ValueError, "CRC"):
            compare(self.ref, self.cap)

    def test_alpha_channel_is_compared(self):
        changed = [[(10, 20, 30, 0), self.rows[0][1]], self.rows[1]]
        self.cap.write_bytes(png_rgba(changed))
        report = compare(self.ref, self.cap, pixel_threshold=8)
        self.assertEqual(report["metrics"]["changed_pixels"], 1)

    def test_bad_threshold_rejected(self):
        with self.assertRaisesRegex(ValueError, "out of range"):
            compare(self.ref, self.cap, max_changed_pixel_ratio=2)


if __name__ == "__main__":
    unittest.main()
