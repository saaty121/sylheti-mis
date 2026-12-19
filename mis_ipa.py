#!/usr/bin/env python3
"""MIS Latin <-> IPA conversion, and the four-way MIS hub.

Part of the Modern International Sylheti (MIS) transliteration system by
Mahbubul Alom. MIS letters and IPA values:

  A /ɐ/  B /b/  C /tʃ/  D /ɖ/  E /e/  F /f/  G /ɡ/  H /h/  I /i/
  J /dʒ/ K /k/  L /l/   M /m/  N /n/  O /ɔ/  P /p/  Q /ɽ/  R /ɾ/
  S /s/  T /ʈ/  U /u/   V /t/  W /d/  X /x/  Y /ʃ/  Z /ŋ/

Exceptions: Q reads /q/ word-initially when the word has another
consonant; Z reads /ɐŋ/ word-initially. Vowel sequences read letter by
letter (AI /ɐi/, OI /ɔi/, AO /ɐɔ/, AU /ɐu/, OU /ɔu/, IO /iɔ/).

IPA -> MIS reverses the table (longest match: tʃ, dʒ first). IPA input
may use /.../ or [...], stress marks (ˈ ˌ) and length (ː) are ignored.
Word-initial /ɐŋ/ becomes Z. Note: IPA /tʃ/ always becomes C and /s/
always S, so IPA->MIS follows the MIS letter rules exactly.

Hub conversions (all pass through MIS, the reference form):
  mis_to_ipa, ipa_to_mis, bengali_to_ipa, ipa_to_bengali,
  nagri_to_ipa, ipa_to_nagri, bengali_to_nagri, nagri_to_bengali.

Usage:
    python3 mis_ipa.py "VUMI KILAN ASO?"        (MIS -> IPA)
    python3 mis_ipa.py --to-mis "/tumi kilɐn ɐsɔ/"  (IPA -> MIS)
    python3 mis_ipa.py --test
"""

import re
import sys

LETTER_IPA = {
    "A": "ɐ", "B": "b", "C": "tʃ", "D": "ɖ", "E": "e", "F": "f",
    "G": "ɡ", "H": "h", "I": "i", "J": "dʒ", "K": "k", "L": "l",
    "M": "m", "N": "n", "O": "ɔ", "P": "p", "Q": "ɽ", "R": "ɾ",
    "S": "s", "T": "ʈ", "U": "u", "V": "t", "W": "d", "X": "x",
    "Y": "ʃ", "Z": "ŋ",
}
VOWELS = set("AEIOU")
IPA_TO_LETTER = {v: k for k, v in LETTER_IPA.items()}
IPA_TO_LETTER["q"] = "Q"
IPA_TO_LETTER["g"] = "G"  # plain g accepted for /ɡ/


def _q_is_qaf(word, i):
    if i != 0:
        return False
    return any(c not in VOWELS and c != "Q" for c in word[1:])


def mis_word_to_ipa(word):
    out = []
    for i, ch in enumerate(word.upper()):
        if ch == "Q" and _q_is_qaf(word.upper(), i):
            out.append("q")
        elif ch == "Z" and i == 0:
            out.append("ɐŋ")
        else:
            out.append(LETTER_IPA.get(ch, ch))
    return "".join(out)


def mis_to_ipa(text):
    return re.sub(r"[A-Za-z]+", lambda m: mis_word_to_ipa(m.group(0)), text)


def ipa_word_to_mis(word):
    w = word.replace("ˈ", "").replace("ˌ", "").replace("ː", "")
    w = w.replace("t͡ʃ", "tʃ").replace("d͡ʒ", "dʒ")
    out = []
    i = 0
    if w.startswith("ɐŋ"):
        out.append("Z")
        i = 2
    while i < len(w):
        two = w[i:i + 2]
        if two in IPA_TO_LETTER:
            out.append(IPA_TO_LETTER[two])
            i += 2
        elif w[i] in IPA_TO_LETTER:
            out.append(IPA_TO_LETTER[w[i]])
            i += 1
        else:
            out.append(w[i])
            i += 1
    return "".join(out)


def ipa_to_mis(text):
    text = text.replace("/", "").replace("[", "").replace("]", "")
    return re.sub(r"[^\s.,!?;:'\"()\-]+",
                  lambda m: ipa_word_to_mis(m.group(0)), text)


# --- hub conversions ---------------------------------------------------------

def _load(name):
    import importlib.util
    import os
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), name)
    spec = importlib.util.spec_from_file_location(name[:-3], path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def bengali_to_ipa(text):
    return mis_to_ipa(_load("mis_bengali.py").bengali_to_mis(text))


def ipa_to_bengali(text):
    return _load("mis_bengali.py").mis_to_bengali(ipa_to_mis(text))


def nagri_to_ipa(text):
    return mis_to_ipa(_load("nagri_to_mis.py").convert_text(text))


def ipa_to_nagri(text):
    return _load("nagri_to_mis.py").mis_to_nagri(ipa_to_mis(text))


def bengali_to_nagri(text):
    return _load("nagri_to_mis.py").mis_to_nagri(
        _load("mis_bengali.py").bengali_to_mis(text))


def nagri_to_bengali(text):
    return _load("mis_bengali.py").mis_to_bengali(
        _load("nagri_to_mis.py").convert_text(text))


TESTS = [
    ("VUMI KILAN ASO?", "tumi kilɐn ɐsɔ?"),
    ("AMI SILET VONE AISI.", "ɐmi sileʈ tɔne ɐisi."),
    ("QURAN", "quɾɐn"),
    ("QAI", "ɽɐi"),
    ("ZTI", "ɐŋʈi"),
    ("HAFLOZG", "hɐflɔŋɡ"),
    ("COTPOTIR", "tʃɔʈpɔʈiɾ"),
    ("YOVEX", "ʃɔtex"),
    ("AIJ ABAOA KILAN?", "ɐidʒ ɐbɐɔɐ kilɐn?"),
    ("BOQO", "bɔɽɔ"),
]


def run_tests():
    fails = 0
    for mis, ipa in TESTS:
        got = mis_to_ipa(mis)
        back = ipa_to_mis(ipa)
        ok = got == ipa and back == mis
        if not ok:
            fails += 1
        print(f"{'OK ' if ok else 'FAIL'} {mis} -> {got} -> {back}" +
              ("" if ok else f"  (expected {ipa})"))
    print(f"{len(TESTS) - fails}/{len(TESTS)} passed")
    return fails


def main():
    args = sys.argv[1:]
    if "--test" in args:
        sys.exit(1 if run_tests() else 0)
    to_mis = "--to-mis" in args
    args = [a for a in args if a != "--to-mis"]
    text = " ".join(args) if args else sys.stdin.read()
    print(ipa_to_mis(text) if to_mis else mis_to_ipa(text))


if __name__ == "__main__":
    main()
