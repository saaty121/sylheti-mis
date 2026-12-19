#!/usr/bin/env python3
"""MIS Latin <-> Bengali script transliteration for Sylheti.

Part of the Modern International Sylheti (MIS) transliteration system by
Mahbubul Alom. MIS is letter-by-letter: A=/ɐ/ B=/b/ C=/tʃ/ D=/ɖ/ E=/e/
F=/f/ G=/ɡ/ H=/h/ I=/i/ J=/dʒ/ K=/k/ L=/l/ M=/m/ N=/n/ O=/ɔ/ P=/p/
Q=/ɽ/ R=/ɾ/ S=/s/ T=/ʈ/ U=/u/ V=/t/ W=/d/ X=/x/ Y=/ʃ/ Z=/ŋ/, with
Q=/q/ word-initially in multi-consonant words and Z=/ɐŋ/ word-initially.

MIS -> Bengali is exact (every MIS letter has one Bengali rendering):
  vowels after a consonant: A া, E ে, I ি, O ো, U ু; vowel sequences
  read letter by letter (AI াই, OI ওই, AO আও, AU আউ, OU ওউ, IO ইও);
  word-initial vowels use independent forms (A আ, E এ, I ই, O ও, U উ);
  consonants: B ব, C চ, D ড, F ফ, G গ, H হ, J জ, K ক, L ল, M ম, N ন,
  P প, Q ড় (ক় for /q/), R র, S স, T ট, V ত, W দ, X খ, Y শ, Z ং
  (অং word-initially). Consonant clusters take hasant (্); a
  word-final consonant takes none. Sentence '.' becomes danda (।).

Bengali -> MIS is best-effort: Bengali script does not mark every
inherent-vowel deletion, so the converter applies Sylheti reading
rules (final inherent vowel deleted; inherent /ɔ/ written O) and
documents its limits. The MIS -> Bengali direction is the reference.

Usage:
    python3 mis_bengali.py "VUMI KILAN ASO?"          (MIS -> Bengali)
    python3 mis_bengali.py --to-mis "তুমি কিলান আসো?"  (Bengali -> MIS)
    python3 mis_bengali.py --test
"""

import re
import sys

VOWELS = set("AEIOU")
CONS_BN = {
    "B": "ব", "C": "চ", "D": "ড", "F": "ফ", "G": "গ", "H": "হ",
    "J": "জ", "K": "ক", "L": "ল", "M": "ম", "N": "ন", "P": "প",
    "Q": "ড়", "R": "র", "S": "স", "T": "ট", "V": "ত", "W": "দ",
    "X": "খ", "Y": "শ",
}
Q_QAF = "ক়"  # ক + nuqta for /q/
SIGNS = {"A": "া", "E": "ে", "I": "ি", "O": "ো", "U": "ু"}
INDEP = {"A": "আ", "E": "এ", "I": "ই", "O": "ও", "U": "উ"}
HASANT = "্"
ANUSVARA = "ং"


def _q_is_qaf(word, i):
    """Q reads /q/ word-initially when the word has another consonant."""
    if i != 0:
        return False
    rest = [c for c in word[1:] if c not in VOWELS and c != "Q"]
    return len(rest) >= 1


def mis_word_to_bengali(word):
    out = []
    i = 0
    n = len(word)
    while i < n:
        ch = word[i]
        if ch in VOWELS:
            # independent vowel (word-initial or after another vowel)
            if i == 0:
                out.append(INDEP[ch])
            else:
                out.append(INDEP[ch])
            i += 1
            continue
        if ch == "Z":
            out.append("অং" if i == 0 else ANUSVARA)
            i += 1
            continue
        if ch == "Q" and _q_is_qaf(word, i):
            base = Q_QAF
        else:
            base = CONS_BN.get(ch)
            if base is None:
                out.append(ch)
                i += 1
                continue
        out.append(base)
        # vowel sign(s) after this consonant
        j = i + 1
        if j < n and word[j] in VOWELS:
            out.append(SIGNS[word[j]])
            j += 1
            # further vowels in the sequence: glide forms for A/E
            while j < n and word[j] in VOWELS:
                out.append({"A": "য়া", "E": "য়"}.get(word[j], INDEP[word[j]]))
                j += 1
            i = j
        else:
            # consonant cluster or word-final consonant
            if j < n:
                out.append(HASANT)
            i = j
    return "".join(out)


def mis_to_bengali(text):
    def repl(m):
        return mis_word_to_bengali(m.group(0))
    text = re.sub(r"[A-Za-z]+", lambda m: repl(m), text)
    return text.replace(".", "।")


# --- Bengali -> MIS (best effort) -------------------------------------------

BN_CONS = {v: k for k, v in CONS_BN.items()}
BN_CONS["ড়"] = "Q"
BN_SIGNS = {v: k for k, v in SIGNS.items()}
BN_INDEP = {v: k for k, v in INDEP.items()}
BN_INDEP["অ"] = "O"  # inherent /ɔ/ written O in MIS reading


def bengali_word_to_mis(word):
    out = []
    i = 0
    n = len(word)
    # tokenise: consonant letters (ড়/ঢ় two-codepoint), signs, indep vowels
    while i < n:
        ch = word[i]
        two = word[i:i + 2]
        if two in ("ড়", "ঢ়"):
            out.append("Q")
            i += 2
            # vowel sign or inherent
            if i < n and word[i] in BN_SIGNS:
                out.append(BN_SIGNS[word[i]])
                i += 1
            elif i < n and word[i] != HASANT:
                out.append("O")
            continue
        if ch in BN_CONS:
            out.append(BN_CONS[ch])
            i += 1
            if i < n and word[i] in BN_SIGNS:
                out.append(BN_SIGNS[word[i]])
                i += 1
                # vowel sequences: independent vowel right after a sign
                while i < n and word[i] in BN_INDEP and word[i] != "অ":
                    out.append(BN_INDEP[word[i]])
                    i += 1
            elif i < n and word[i] == HASANT:
                i += 1  # cluster: no vowel
            elif i < n:
                out.append("O")  # inherent vowel, medial
            # word-final: inherent deleted
            continue
        if ch in BN_INDEP:
            out.append(BN_INDEP[ch])
            i += 1
            continue
        if ch == ANUSVARA:
            out.append("Z")
            i += 1
            continue
        if ch == HASANT:
            i += 1
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def bengali_to_mis(text):
    text = text.replace("।", ".")
    return re.sub(r"[\u0980-\u09FF]+",
                  lambda m: bengali_word_to_mis(m.group(0)), text)


TESTS = [
    ("VUMI KILAN ASO?", "তুমি কিলান আসো?"),
    ("AMI BALA ASI.", "আমি বালা আসি।"),
    ("VUMAR NAM KIVA?", "তুমার নাম কিতা?"),
    ("AMI SILET VONE AISI.", "আমি সিলেট তোনে আইসি।"),
    ("AIJ KUB GOROM.", "আইজ কুব গোরোম।"),
    ("BOQO GAS", "বোড়ো গাস"),
    ("BAZLA", "বাংলা"),
    ("QURAN", "ক়ুরান"),
    ("ZTI", "অংটি"),
    ("BRIYTI", "ব্রিশ্টি"),
    ("MULLA", "মুল্লা"),
    ("XELAIBAE", "খেলাইবায়"),
    ("AMMU AMI BAV XAIVAM", "আম্মু আমি বাত খাইতাম"),
    ("FOQIVAM", "ফোড়িতাম"),
    ("SUNWOR", "সুন্দোর"),
    ("ISXUL", "ইস্খুল"),
    ("ABAOA", "আবাওয়া"),
    ("WAKA GUNO", "দাকা গুনো"),
]


def run_tests():
    fails = 0
    for mis, bn in TESTS:
        got = mis_to_bengali(mis)
        ok = got == bn
        if not ok:
            fails += 1
        print(f"{'OK ' if ok else 'FAIL'} {mis} -> {got}" +
              ("" if ok else f"  (expected {bn})"))
    print(f"{len(TESTS) - fails}/{len(TESTS)} passed")
    return fails


def main():
    args = sys.argv[1:]
    if "--test" in args:
        sys.exit(1 if run_tests() else 0)
    to_mis = "--to-mis" in args
    args = [a for a in args if a != "--to-mis"]
    text = " ".join(args) if args else sys.stdin.read()
    print(bengali_to_mis(text) if to_mis else mis_to_bengali(text))


if __name__ == "__main__":
    main()
