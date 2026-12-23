#!/usr/bin/env python3
"""MIS Latin <-> Sylheti Nagri conversion.

Author: Mahbubul Alom. Correspondence table supplied by the author
on 23 December 2026 (Syl-latn - Syl-nagri):

    A - ꠀ, ꠣ    B - ꠛ, ꠜ    C - ꠌ        D - ꠒ, ꠓ
    E - ꠄ, ꠦ    F - ꠚ        G - ꠉ, ꠊ    H - ꠢ
    I - ꠁ, ꠤ    J - ꠎ, ꠏ    K - ꠇ        L - ꠟ
    M - ꠝ        N - ꠘ        O - ꠅ, ꠧ    P - ꠙ
    Q - ꠠ        R - ꠞ        S - ꠍ        T - ꠐ, ꠑ
    U - ꠃ, ꠥ    V - ꠔ, ꠕ    W - ꠖ, ꠗ    X - ꠈ
    Y - ꠡ        Z - ꠋ        Oi - ꠂ, ꠅꠤ

The first-listed Nagri form is the MIS -> Nagri default; the second
form (the high-tone partner) is recognised on Nagri input and merges
into the same MIS letter, because MIS has no tone marks.

Usage:
    python3 mis_nagri.py "VUMI KILAN ASO?"     # MIS -> Nagri
    python3 mis_nagri.py --to-mis "ꠔꠥꠝꠤ"      # Nagri -> MIS
"""
import re
import sys

MIS_CONS = {"B": "ꠛ", "C": "ꠌ", "D": "ꠒ", "F": "ꠚ", "G": "ꠉ",
            "H": "ꠢ", "J": "ꠎ", "K": "ꠇ", "L": "ꠟ", "M": "ꠝ",
            "N": "ꠘ", "P": "ꠙ", "Q": "ꠠ", "R": "ꠞ", "S": "ꠍ",
            "T": "ꠐ", "V": "ꠔ", "W": "ꠖ", "X": "ꠈ", "Y": "ꠡ"}
VOWEL_LETTER = {"A": "ꠀ", "I": "ꠁ", "U": "ꠃ", "E": "ꠄ", "O": "ꠅ"}
VOWEL_SIGN = {"A": "ꠣ", "I": "ꠤ", "U": "ꠥ", "E": "ꠦ", "O": "ꠧ"}
ANUSVARA = "ꠋ"   # Z
DVISVARA = "ꠂ"   # Oi sign
HASANTA = "꠆"

NG_INDEP = {v: k for k, v in VOWEL_LETTER.items()}
NG_SIGN = {v: k for k, v in VOWEL_SIGN.items()}
NG_CONS = {"ꠇ": "K", "ꠈ": "X", "ꠉ": "G", "ꠊ": "G", "ꠌ": "C",
           "ꠍ": "S", "ꠎ": "J", "ꠏ": "J", "ꠐ": "T", "ꠑ": "T",
           "ꠒ": "D", "ꠓ": "D", "ꠔ": "V", "ꠕ": "V", "ꠖ": "W",
           "ꠗ": "W", "ꠘ": "N", "ꠙ": "P", "ꠚ": "F", "ꠛ": "B",
           "ꠜ": "B", "ꠝ": "M", "ꠞ": "R", "ꠟ": "L", "ꠠ": "Q",
           "ꠡ": "Y", "ꠢ": "H"}
NG_EXC = {"ꠍꠤꠟꠐꠤ": "SILETI", "ꠍꠤꠟꠦꠐ": "SILET",
          "ꠓꠣꠇꠣ": "WAKA", "ꠛꠦꠘꠇ": "BEZK",
          "ꠞꠇ꠆ꠔ": "ROXVO", "ꠁꠌ꠆ꠍꠣ": "ICCA",
          "ꠌꠣꠘꠌꠠꠣ": "SANCOQA"}
DELETE_BEFORE = set("ꠞꠐꠑꠌꠍꠎꠏꠡꠇꠈ")
NEVER_DELETE = set("ꠟꠞꠝ")


def _mis_word_to_nagri(word):
    w = word.upper()
    out, i, n = [], 0, len(w)
    while i < n:
        ch = w[i]
        if ch == "Z":
            out.append("ꠀꠋ" if i == 0 else ANUSVARA)
            i += 1
        elif ch in VOWEL_LETTER:
            if ch == "O" and i + 1 < n and w[i + 1] == "I":
                out.append("ꠅꠤ")  # independent Oi
                i += 2
            else:
                out.append(VOWEL_LETTER[ch])
                i += 1
        elif ch in MIS_CONS:
            out.append(MIS_CONS[ch])
            i += 1
            vows = []
            while i < n and w[i] in VOWEL_LETTER:
                vows.append(w[i])
                i += 1
            if not vows:
                if i < n:
                    out.append(HASANTA)
            elif vows == ["O"]:
                if i >= n:
                    out.append(VOWEL_SIGN["O"])
            elif vows == ["O", "I"]:
                out.append(DVISVARA)
            else:
                out.append(VOWEL_SIGN[vows[0]])
                for k in range(1, len(vows)):
                    # ꠂ is only ঐ/ৈ (OI); AI writes ꠣꠁ (author, 23 Dec 2026)
                    if vows[k] == "I" and vows[k - 1] == "O":
                        out.append(DVISVARA)
                    else:
                        out.append(VOWEL_LETTER[vows[k]])
        else:
            out.append(ch)
            i += 1
    return "".join(out)


def mis_to_nagri(text):
    """Convert MIS Latin text to Sylheti Nagri (author's table)."""
    return re.sub(r"[A-Za-z]+", lambda m: _mis_word_to_nagri(m.group()), text)


def _ng_word_to_mis(w):
    if w in NG_EXC:
        return NG_EXC[w]
    out, prev_vowel, i, n = [], False, 0, len(w)
    while i < n:
        ch = w[i]
        if ch in NG_INDEP:
            out.append(NG_INDEP[ch]); prev_vowel = True; i += 1; continue
        if ch == ANUSVARA:
            out.append("Z"); prev_vowel = False; i += 1; continue
        if ch == DVISVARA:
            out.append("OI"); prev_vowel = True; i += 1; continue
        if ch in NG_SIGN:
            out.append(NG_SIGN[ch]); prev_vowel = True; i += 1; continue
        if ch in (HASANTA, "꠬"):
            prev_vowel = False; i += 1; continue
        if ch in NG_CONS:
            letter = NG_CONS[ch]
            nx = w[i + 1] if i + 1 < n else None
            if nx in (HASANTA, "꠬"):
                out.append(letter); prev_vowel = False; i += 1; continue
            if nx in NG_SIGN:
                out.append(letter + NG_SIGN[nx]); prev_vowel = True; i += 2; continue
            if nx == DVISVARA:
                out.append(letter + "OI"); prev_vowel = True; i += 2; continue
            if nx == ANUSVARA:
                out.append(letter + "O"); prev_vowel = True; i += 1; continue
            if nx is None:
                out.append(letter); prev_vowel = False
            elif nx in NG_INDEP:
                out.append(letter + "O"); prev_vowel = True
            elif nx in NG_CONS:
                nx2 = w[i + 2] if i + 2 < n else None
                nxt_has_vowel = nx2 in NG_SIGN or nx2 in (DVISVARA, ANUSVARA)
                delete = (prev_vowel and nxt_has_vowel
                          and ch not in NEVER_DELETE
                          and (nx in DELETE_BEFORE or nx == ch))
                if delete:
                    out.append(letter); prev_vowel = False
                else:
                    out.append(letter + "O"); prev_vowel = True
            else:
                out.append(letter + "O"); prev_vowel = True
            i += 1; continue
        if ch in "꠨꠩꠪꠫":
            out.append(","); i += 1; continue
        out.append(ch); i += 1
    return "".join(out)


def nagri_to_mis(text):
    """Convert Sylheti Nagri text to MIS Latin (author's table)."""
    return re.sub(r"[\ua800-\ua82f]+", lambda m: _ng_word_to_mis(m.group()), text)


TESTS = [
    ("SILET", "ꠍꠤꠟꠦꠐ"), ("VUMI", "ꠔꠥꠝꠤ"), ("XAM", "ꠈꠣꠝ"),
    ("SA", "ꠍꠣ"), ("MAS", "ꠝꠣꠍ"), ("KIVA", "ꠇꠤꠔꠣ"),
    ("FANI", "ꠚꠣꠘꠤ"), ("OI", "ꠅꠤ"), ("BOI", "ꠛꠂ"),
    ("VUMI KILAN ASO?", "ꠔꠥꠝꠤ ꠇꠤꠟꠣꠘ ꠀꠍꠧ?"),
]


def run_tests():
    ok = 0
    for mis, ng in TESTS:
        got = mis_to_nagri(mis)
        assert got == ng, (mis, got, ng)
        back = nagri_to_mis(ng)
        assert back == mis, (ng, back, mis)
        ok += 1
    print(f"mis_nagri: {ok}/{len(TESTS)} round-trip tests passed")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        run_tests()
    elif len(sys.argv) > 2 and sys.argv[1] == "--to-mis":
        print(nagri_to_mis(" ".join(sys.argv[2:])))
    elif len(sys.argv) > 1:
        print(mis_to_nagri(" ".join(sys.argv[1:])))
    else:
        run_tests()
