#!/usr/bin/env python3
"""WCAG 2.2 contrast ratio for two hex colours.

Original implementation. No third-party code.

Usage:
    python3 contrast.py "#777777" "#ffffff"
    python3 contrast.py 777 fff
"""
import re
import sys

HEX3 = re.compile(r"^#?([0-9a-fA-F]{3})$")
HEX6 = re.compile(r"^#?([0-9a-fA-F]{6})$")


def parse_hex(value):
    """Return (r, g, b) as ints 0-255, or raise ValueError."""
    if not isinstance(value, str):
        raise ValueError("colour must be a string, got %r" % (value,))
    s = value.strip()
    m6 = HEX6.match(s)
    if m6:
        h = m6.group(1)
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    m3 = HEX3.match(s)
    if m3:
        h = m3.group(1)
        return tuple(int(c * 2, 16) for c in h)
    raise ValueError("invalid hex colour: %r (expected 3 or 6 hex digits, optional leading #)" % (value,))


def _channel(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def relative_luminance(rgb):
    r, g, b = rgb
    return 0.2126 * _channel(r) + 0.7152 * _channel(g) + 0.0722 * _channel(b)


def contrast_ratio(fg, bg):
    """Ratio as a float. Symmetric: order does not change the value."""
    l1 = relative_luminance(parse_hex(fg))
    l2 = relative_luminance(parse_hex(bg))
    lighter, darker = (l1, l2) if l1 >= l2 else (l2, l1)
    return (lighter + 0.05) / (darker + 0.05)


def report(fg, bg):
    ratio = contrast_ratio(fg, bg)
    large = 18.66  # px bold, or 24px regular
    return {
        "foreground": fg,
        "background": bg,
        "ratio": round(ratio, 2),
        "aa_normal": ratio >= 4.5,
        "aa_large": ratio >= 3.0,
        "aaa_normal": ratio >= 7.0,
        "aaa_large": ratio >= 4.5,
        "note": "Contrast is one success criterion. It is not WCAG conformance.",
    }


def main(argv):
    if len(argv) != 3:
        print("usage: contrast.py <foreground> <background>", file=sys.stderr)
        return 2
    try:
        r = report(argv[1], argv[2])
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    print("foreground %s on background %s" % (r["foreground"], r["background"]))
    print("ratio %.2f:1" % r["ratio"])
    for key, label in (("aa_normal", "AA normal text (4.5:1)"), ("aa_large", "AA large text (3:1)"),
                       ("aaa_normal", "AAA normal text (7:1)"), ("aaa_large", "AAA large text (4.5:1)")):
        print("  %-28s %s" % (label, "PASS" if r[key] else "FAIL"))
    print(r["note"])
    return 0 if r["aa_normal"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
