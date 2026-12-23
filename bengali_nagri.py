#!/usr/bin/env python3
"""Bengali <-> Sylheti Nagri conversion.

Author: Mahbubul Alom. Nagri -> Bengali correspondence table supplied
by the author on 23 December 2026:

    ꠀ - আ        ꠁ - ই, ঈ     ꠃ - উ, ঊ     ꠄ - এ        ꠅ - ও, অ
    ꠇ - ক        ꠈ - খ        ꠉ - গ        ꠊ - ঘ        ꠌ - চ
    ꠍ - ছ, স     ꠎ - জ, য     ꠏ - ঝ        ꠐ - ট        ꠑ - ঠ
    ꠒ - ড        ꠓ - ঢ        ꠔ - ত        ꠕ - থ        ꠖ - দ
    ꠗ - ধ        ꠘ - ন, ণ, ঞ, ঁ  ꠙ - প     ꠚ - ফ        ꠛ - ব
    ꠜ - ভ        ꠝ - ম        ꠞ - র        ꠟ - ল        ꠠ - ড়, ঢ়
    ꠡ - শ, ষ, স  ꠢ - হ        ꠣ - া        ꠤ - ি, ী     ꠥ - ু, ূ
    ꠦ - ে        ꠧ - ো        ꠂ - ৈ        ꠋ - ং, ঙ     ꠆ - ্

Conversion runs through MIS Latin, the standard form
(Bengali -> MIS -> Nagri and Nagri -> MIS -> Bengali), so both
directions follow the author's Bengali and Nagri tables exactly.

Usage:
    python3 bengali_nagri.py "তুমি কিলান আসো?"          # Bengali -> Nagri
    python3 bengali_nagri.py --to-bengali "ꠔꠥꠝꠤ"       # Nagri -> Bengali
"""
import sys

from mis_bengali import bengali_to_mis, mis_to_bengali
from mis_nagri import mis_to_nagri, nagri_to_mis


def bengali_to_nagri(text):
    """Convert Bengali-script Sylheti to Sylheti Nagri (via MIS)."""
    return mis_to_nagri(bengali_to_mis(text))


def nagri_to_bengali(text):
    """Convert Sylheti Nagri to Bengali script (via MIS)."""
    return mis_to_bengali(nagri_to_mis(text))


TESTS = [
    ("তুমি কিলান আসো?", "ꠔꠥꠝꠤ ꠇꠤꠟꠣꠘ ꠀꠍꠧ?"),
    ("সিলেট", "ꠍꠤꠟꠦꠐ"),
    ("খাম", "ꠈꠣꠝ"),
]


def run_tests():
    ok = 0
    for bn, ng in TESTS:
        got = bengali_to_nagri(bn)
        assert got == ng, (bn, got, ng)
        ok += 1
    assert nagri_to_bengali("ꠔꠥꠝꠤ") == "তুমি"
    print(f"bengali_nagri: {ok}/{len(TESTS)} tests passed")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        run_tests()
    elif len(sys.argv) > 2 and sys.argv[1] == "--to-bengali":
        print(nagri_to_bengali(" ".join(sys.argv[2:])))
    elif len(sys.argv) > 1:
        print(bengali_to_nagri(" ".join(sys.argv[1:])))
    else:
        run_tests()
