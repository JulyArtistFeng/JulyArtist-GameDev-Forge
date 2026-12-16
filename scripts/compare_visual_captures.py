"""Compare matched PNG captures; pixel metrics support, but do not replace, visual review."""
import argparse
import hashlib
import json
import math
import struct
import zlib
from pathlib import Path

SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 128 * 1024 * 1024
MAX_PIXELS = 40_000_000


def insist(condition, message):
    if not condition:
        raise ValueError(message)


def _paeth(a, b, c):
    p = a + b - c
    pa, pb, pc = abs(p-a), abs(p-b), abs(p-c)
    return a if pa <= pb and pa <= pc else (b if pb <= pc else c)


def decode_png(path):
    path = Path(path)
    insist(path.is_file() and 0 < path.stat().st_size <= MAX_BYTES,
           "missing or oversized PNG: " + str(path))
    data = path.read_bytes()
    insist(data.startswith(SIGNATURE), "invalid PNG signature: " + str(path))
    pos, header, compressed, ended = 8, None, [], False
    while pos + 12 <= len(data):
        size, kind = struct.unpack_from(">I4s", data, pos)
        end = pos + 8 + size
        insist(end + 4 <= len(data), "truncated PNG chunk")
        payload = data[pos+8:end]
        crc = struct.unpack_from(">I", data, end)[0]
        insist(zlib.crc32(kind + payload) == crc, "PNG CRC mismatch")
        if kind == b"IHDR":
            insist(header is None and pos == 8 and size == 13, "invalid PNG IHDR")
            header = struct.unpack(">IIBBBBB", payload)
        elif kind == b"IDAT":
            insist(header is not None and not ended, "misordered PNG IDAT")
            compressed.append(payload)
        elif kind == b"IEND":
            insist(size == 0 and end + 4 == len(data), "invalid PNG IEND")
            ended = True
            break
        elif kind[0] & 32 == 0 and kind not in (b"PLTE",):
            raise ValueError("unsupported critical PNG chunk " + kind.decode("ascii", "replace"))
        pos = end + 4
    insist(header is not None and compressed and ended, "incomplete PNG")
    width, height, depth, colour, compression, filtering, interlace = header
    insist(0 < width * height <= MAX_PIXELS, "PNG dimensions exceed safe limit")
    insist(depth == 8 and colour in (0, 2, 4, 6),
           "supported PNG formats are 8-bit grayscale, RGB, grayscale-alpha or RGBA")
    insist(compression == 0 and filtering == 0 and interlace == 0,
           "unsupported PNG compression, filter or interlace method")
    channels = {0: 1, 2: 3, 4: 2, 6: 4}[colour]
    stride = width * channels
    decoder = zlib.decompressobj()
    raw = decoder.decompress(b"".join(compressed)) + decoder.flush()
    insist(decoder.eof and not decoder.unused_data, "invalid PNG image stream")
    insist(len(raw) == height * (stride + 1), "invalid PNG scanline length")

    previous = bytearray(stride)
    rgba = bytearray(width * height * 4)
    offset = 0
    for y in range(height):
        filter_type = raw[offset]
        scan = raw[offset+1:offset+1+stride]
        offset += stride + 1
        insist(filter_type in (0, 1, 2, 3, 4), "unknown PNG row filter")
        recon = bytearray(stride)
        for i, value in enumerate(scan):
            left = recon[i-channels] if i >= channels else 0
            up = previous[i]
            upper_left = previous[i-channels] if i >= channels else 0
            if filter_type == 1:
                predictor = left
            elif filter_type == 2:
                predictor = up
            elif filter_type == 3:
                predictor = (left + up) // 2
            elif filter_type == 4:
                predictor = _paeth(left, up, upper_left)
            else:
                predictor = 0
            recon[i] = (value + predictor) & 255
        for x in range(width):
            src, dst = x * channels, (y * width + x) * 4
            if colour == 0:
                gray = recon[src]
                rgba[dst:dst+4] = bytes((gray, gray, gray, 255))
            elif colour == 2:
                rgba[dst:dst+4] = bytes((recon[src], recon[src+1], recon[src+2], 255))
            elif colour == 4:
                gray, alpha = recon[src], recon[src+1]
                rgba[dst:dst+4] = bytes((gray, gray, gray, alpha))
            else:
                rgba[dst:dst+4] = recon[src:src+4]
        previous = recon
    return width, height, bytes(rgba), hashlib.sha256(data).hexdigest()


def _chunk(kind, payload):
    return (struct.pack(">I", len(payload)) + kind + payload
            + struct.pack(">I", zlib.crc32(kind + payload)))


def write_heatmap(path, width, height, errors):
    rows = bytearray()
    for y in range(height):
        rows.append(0)
        for x in range(width):
            value = errors[y * width + x]
            rows.extend((value, value, value, 255))
    png = (SIGNATURE
           + _chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
           + _chunk(b"IDAT", zlib.compress(bytes(rows), 9))
           + _chunk(b"IEND", b""))
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(png)


def compare(reference, capture, pixel_threshold=8, max_mean_absolute_error=None,
            max_changed_pixel_ratio=None, diff_output=None):
    insist(type(pixel_threshold) is int and 0 <= pixel_threshold <= 255,
           "pixel threshold must be an integer from 0 to 255")
    for value, label, upper in (
        (max_mean_absolute_error, "maximum mean absolute error", 255.0),
        (max_changed_pixel_ratio, "maximum changed-pixel ratio", 1.0),
    ):
        if value is not None:
            insist(type(value) in (int, float) and math.isfinite(value) and 0 <= value <= upper,
                   label + " is out of range")
    rw, rh, ref, ref_hash = decode_png(reference)
    cw, ch, cap, cap_hash = decode_png(capture)
    insist((rw, rh) == (cw, ch), "capture dimensions differ; normalize viewport before comparison")
    errors, histogram = [], [0] * 256
    channel_total = changed = 0
    for i in range(0, len(ref), 4):
        delta = max(abs(ref[i+j] - cap[i+j]) for j in range(4))
        errors.append(delta)
        histogram[delta] += 1
        channel_total += sum(abs(ref[i+j] - cap[i+j]) for j in range(4))
        if delta > pixel_threshold:
            changed += 1
    pixels = rw * rh
    cumulative, p95 = 0, 0
    target = math.ceil(pixels * 0.95)
    for value, count in enumerate(histogram):
        cumulative += count
        if cumulative >= target:
            p95 = value
            break
    mean = channel_total / (pixels * 4)
    ratio = changed / pixels
    thresholds_active = max_mean_absolute_error is not None or max_changed_pixel_ratio is not None
    passed = ((max_mean_absolute_error is None or mean <= max_mean_absolute_error)
              and (max_changed_pixel_ratio is None or ratio <= max_changed_pixel_ratio))
    report = {
        "format": "visual-diff-report/1",
        "reference": {"path": str(reference), "sha256": ref_hash},
        "capture": {"path": str(capture), "sha256": cap_hash},
        "dimensions": {"width": rw, "height": rh},
        "metrics": {
            "pixel_threshold": pixel_threshold,
            "changed_pixels": changed,
            "changed_pixel_ratio": ratio,
            "mean_absolute_error": mean,
            "p95_pixel_error": p95,
            "max_pixel_error": max(errors, default=0),
            "identical": channel_total == 0,
        },
        "thresholds": {
            "max_mean_absolute_error": max_mean_absolute_error,
            "max_changed_pixel_ratio": max_changed_pixel_ratio,
        },
        "verdict": ("within_threshold" if passed else "exceeds_threshold")
                   if thresholds_active else "measured_only",
    }
    if diff_output is not None:
        write_heatmap(diff_output, rw, rh, errors)
        report["diff_heatmap"] = str(diff_output)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--pixel-threshold", type=int, default=8)
    parser.add_argument("--max-mean-absolute-error", type=float)
    parser.add_argument("--max-changed-pixel-ratio", type=float)
    parser.add_argument("--diff-output", type=Path)
    parser.add_argument("--output-report", type=Path)
    args = parser.parse_args()
    try:
        report = compare(args.reference, args.capture, args.pixel_threshold,
                         args.max_mean_absolute_error, args.max_changed_pixel_ratio,
                         args.diff_output)
        rendered = json.dumps(report, ensure_ascii=False, indent=2)
        if args.output_report:
            args.output_report.parent.mkdir(parents=True, exist_ok=True)
            args.output_report.write_text(rendered + "\n", encoding="utf-8")
        print(rendered)
        return 1 if report["verdict"] == "exceeds_threshold" else 0
    except (OSError, ValueError, TypeError, struct.error, zlib.error) as error:
        parser.exit(2, "CHECK: " + str(error) + "\n")


if __name__ == "__main__":
    raise SystemExit(main())
