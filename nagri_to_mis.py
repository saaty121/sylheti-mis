#!/usr/bin/env python3
"""Sylheti Nagri -> MIS Latin converter.

Converts Syloti Nagri (Unicode U+A800..U+A82F) text to Modern International
Sylheti (MIS) Latin orthography by Mahbubul Alom: letter-by-letter,
A=/ɐ/ B=/b/ C=/tʃ/ D=/ɖ/ E=/e/ F=/f/ G=/ɡ/ H=/h/ I=/i/ J=/dʒ/ K=/k/
L=/l/ M=/m/ N=/n/ O=/ɔ/ P=/p/ Q=/ɽ/ R=/ɾ/ S=/s/ T=/ʈ/ U=/u/ V=/t/
W=/d/ X=/x/ Y=/ʃ/ Z=/ŋ/, with Q=/q/ word-initially in multi-consonant
words and Z=/ɐŋ/ word-initially (neither arises from Nagri input except
the RRO-initial case noted in CONVERSION-TABLE.md).

Nagri phonetic values follow the Syloti Nagri character database
(r12a.github.io/scripts/sylo) and the Unicode code chart:
  - consonants carry inherent /ɔ/; the inherent vowel is normally not
    pronounced word-finally (vowel sign OO ꠧ marks a pronounced final /ɔ/);
  - historically aspirated letters (KHO, GHO, CHO, ...) are deaspirated
    in Sylheti and instead carry high tone on the following vowel;
  - KO/KHO are /x/, realized [k] next to /i/ or /u/ and when geminated;
  - CO/CHO are /s/ (deaffricated), JO/JHO /z~dʒ/, PO/PHO /ɸ~f/;
  - DVISVARA ꠂ is the diphthong /ɔi/; ANUSVARA ꠋ is coda /ŋ/.

MIS does not mark tone, so high-tone letters merge with their plain
counterparts (documented information loss; see CONVERSION-TABLE.md).

Usage:
    python3 nagri_to_mis.py "ꠍꠤꠟꠐꠤ ꠘꠣꠉꠞꠤ"
    python3 nagri_to_mis.py --report < file.txt
    python3 nagri_to_mis.py --reverse "SILETI NAGRI"   (MIS -> Nagri)
    python3 nagri_to_mis.py --test
"""

import re
import sys
import unicodedata

# --- Nagri inventory -------------------------------------------------------

INDEP_VOWELS = {
    "\ua800": "A",  # ꠀ LETTER A   /a/
    "\ua801": "I",  # ꠁ LETTER I   /i/
    "\ua803": "U",  # ꠃ LETTER U   /u~ʊ/
    "\ua804": "E",  # ꠄ LETTER E   /e~æ~ɛ/
    "\ua805": "O",  # ꠅ LETTER O   /ɔ~o/
}

VOWEL_SIGNS = {
    "\ua823": "A",  # ꠣ VOWEL SIGN A  /a/
    "\ua824": "I",  # ꠤ VOWEL SIGN I  /i/
    "\ua825": "U",  # ꠥ VOWEL SIGN U  /u~ʊ/
    "\ua826": "E",  # ꠦ VOWEL SIGN E  /e~æ~ɛ/
    "\ua827": "O",  # ꠧ VOWEL SIGN OO /ɔ/ (explicit; final consonant is not a coda)
}

DVISVARA = "\ua802"    # ꠂ /ɔi/ -> OI
ANUSVARA = "\ua80b"    # ꠋ /ŋ/  -> Z
HASANTA = "\ua806"     # ꠆ virama (conjunct-forming)
ALT_HASANTA = "\ua82c" # ꠬ virama (non-conjunct)
VIRAMAS = {HASANTA, ALT_HASANTA}

# Consonant letters -> MIS letter. High-tone (historically aspirated)
# letters map to the same MIS letter as their plain counterparts.
CONSONANTS = {
    "\ua807": "X",  # ꠇ KO   /x/ ([k] next to i/u, geminated -> K, see rule)
    "\ua808": "X",  # ꠈ KHO  /x/ high tone
    "\ua809": "G",  # ꠉ GO   /ɡ/
    "\ua80a": "G",  # ꠊ GHO  /ɡ/ high tone
    "\ua80c": "S",  # ꠌ CO   /s~tʃ/ -> S (Sylheti deaffrication)
    "\ua80d": "S",  # ꠍ CHO  /s~tʃ/ high tone
    "\ua80e": "J",  # ꠎ JO   /z~dʒ/ -> J (MIS has no /z/ letter)
    "\ua80f": "J",  # ꠏ JHO  /z~dʒ/ high tone
    "\ua810": "T",  # ꠐ TTO  /ʈ/
    "\ua811": "T",  # ꠑ TTHO /ʈ/ high tone
    "\ua812": "D",  # ꠒ DDO  /ɖ/
    "\ua813": "D",  # ꠓ DDHO /ɖ/ high tone
    "\ua814": "V",  # ꠔ TO   /t̪/
    "\ua815": "V",  # ꠕ THO  /t̪/ high tone
    "\ua816": "W",  # ꠖ DO   /d̪/
    "\ua817": "W",  # ꠗ DHO  /d̪/ high tone
    "\ua818": "N",  # ꠘ NO   /n/
    "\ua819": "F",  # ꠙ PO   /ɸ~f~p/ -> F (Sylheti fricative)
    "\ua81a": "F",  # ꠚ PHO  /ɸ~f/ high tone
    "\ua81b": "B",  # ꠛ BO   /b/
    "\ua81c": "B",  # ꠜ BHO  /b/ high tone
    "\ua81d": "M",  # ꠝ MO   /m/
    "\ua81e": "R",  # ꠞ RO   /ɾ/
    "\ua81f": "L",  # ꠟ LO   /l/
    "\ua820": "Q",  # ꠠ RRO  /ɽ/
    "\ua821": "Y",  # ꠡ SO   /ʃ/
    "\ua822": "H",  # ꠢ HO   /ɦ/
}

KO_LETTERS = {"\ua807", "\ua808"}

POETRY_MARKS = {"\ua828", "\ua829", "\ua82a", "\ua82b"}  # ꠨ ꠩ ꠪ ꠫

BENGALI_DIGITS = {chr(0x09E6 + i): str(i) for i in range(10)}
DANDAS = {"\u0964", "\u0965"}          # । ॥ -> .
FLOWER_MARK = "\u2055"                  # ⁕ used as sentence separator on sylwiki -> .
TONE_MARKS = {"\u02bc", "\u02b9"}       # ʼ high-tone marker (dropped; MIS has no tone)
FORMATTING = {"\u200c", "\u200d", "\ufeff"}  # ZWNJ, ZWJ, BOM (dropped)

# Word-level overrides for documented exceptions (Nagri word -> MIS).
# MediaWiki's Language Converter supports the same mechanism
# (word-level conversion rules and manual markup).
EXCEPTIONS = {
    # ꠞꠇ꠆ꠔ /ɾɔxt̪ɔ/ "blood": final inherent /ɔ/ is pronounced
    # (r12a transcription), against the default final-coda rule.
    "\ua81e\ua807\ua806\ua814": "ROXVO",
    # ꠁꠌ꠆ꠍꠣ /itʃtʃa/ "desire": geminate affricate keeps /tʃ/
    # in this tatsama word (r12a transcription); default gives ISSA.
    "\ua801\ua80c\ua806\ua80d\ua823": "ICCA",
    # ꠌꠣꠘꠌꠠꠣ /santʃɔɽa/: tatsama; NO deletes and CO keeps /tʃɔ/
    # (r12a transcription); default gives SANSOQA.
    "\ua80c\ua823\ua818\ua80c\ua820\ua823": "SANCOQA",
    # ꠛꠦꠘꠇ "bank": loanword spelled without anusvara on sylwiki;
    # pronounced /bɛŋk/; default gives BENOX.
    "\ua81b\ua826\ua818\ua807": "BEZK",
    # ꠍꠤꠟꠐꠤ "Sylheti": LO's inherent vowel is lexically /e/
    # ([sileʈi]); also Mahbubul Alom's established MIS spelling.
    # Default gives SILOTI.
    "\ua80d\ua824\ua81f\ua810\ua824": "SILETI",
    # ꠍꠤꠟꠦꠐ "Sylhet": his established MIS spelling.
    "\ua80d\ua824\ua81f\ua826\ua810": "SILET",
    # ꠓꠣꠇꠣ "Dhaka": his established MIS spelling WAKA
    # (Nagri phonetics alone give DAXA, r12a [ɖáxa]).
    "\ua813\ua823\ua807\ua823": "WAKA",
}

# Nagri letters that carry high tone (from lost /h/); MIS has no tone
# mark, so each merges with its low-tone partner. Words containing
# these (or the tone apostrophe U+02BC) lose tone in conversion.
HIGH_TONE = {"\ua808", "\ua80a", "\ua80d", "\ua80f", "\ua811",
             "\ua813", "\ua815", "\ua817", "\ua81a", "\ua81c"}

# Inherent-vowel deletion (bare consonant without hasanta): the inherent
# /ɔ/ deletes when the previous syllable ended in a vowel, the consonant
# is not LO/RO/MO, and the next consonant carries an explicit vowel and
# is RO, a retroflex stop, an affricate/sibilant (CO CHO JO JHO SO), or
# the same letter (geminate). Attested: naɡɾi, lexɾa, ekta, dinta,
# mɔimɔnʃiŋ, sinnito, udʒapon. Kept: silɔʈi (LO), nodir (before DO),
# goɽi (before RRO), sadhinotar (before TO), atmossomorpon (MO).
# Remaining lexical cases are flagged for review / EXCEPTIONS.
DELETE_BEFORE = {"\ua81e", "\ua810", "\ua811", "\ua80c", "\ua80d",
                 "\ua80e", "\ua80f", "\ua821", "\ua807", "\ua808"}
NEVER_DELETE = {"\ua81f", "\ua81e", "\ua81d"}  # LO, RO, MO

NAGRI_RANGE = range(0xA800, 0xA830)


def _is_nagri(ch):
    return ord(ch) in NAGRI_RANGE


class Report:
    def __init__(self):
        self.nagri_chars = 0
        self.converted = 0        # Nagri chars mapped by a rule
        self.passthrough = 0      # Nagri chars passed through (poetry marks)
        self.unknown = {}         # char -> count (Nagri block, unmapped)
        self.tone_dropped = 0
        self.tone_words = []      # words losing high tone in conversion
        self.exception_words = []
        self.words = 0

    def coverage(self):
        if not self.nagri_chars:
            return 100.0
        return 100.0 * self.converted / self.nagri_chars

    def summary(self):
        lines = [
            f"Nagri characters: {self.nagri_chars}",
            f"Converted by rule: {self.converted} ({self.coverage():.2f}%)",
            f"Passed through (poetry marks): {self.passthrough}",
            f"Tone marks dropped: {self.tone_dropped}",
            f"Words converted: {self.words}",
        ]
        if self.unknown:
            lines.append("Unknown Nagri characters:")
            for ch, n in sorted(self.unknown.items()):
                lines.append(f"  U+{ord(ch):04X} {ch} x{n}")
        if self.exception_words:
            lines.append("Exception-list words used: " + ", ".join(self.exception_words))
        if self.tone_words:
            lines.append(f"Words losing high tone: {len(self.tone_words)}")
        return "\n".join(lines)


def _syllable_vowel(word, i):
    """Vowel carried by the consonant at word[i], for KO->K adjacency.

    Returns 'I', 'U', 'A', 'E', 'O' (inherent or sign), 'OI' for dvisvara,
    or None if the consonant is a coda (virama or word-final bare).
    """
    nxt = word[i + 1] if i + 1 < len(word) else None
    if nxt in VOWEL_SIGNS:
        return VOWEL_SIGNS[nxt]
    if nxt == DVISVARA:
        return "OI"
    if nxt in VIRAMAS:
        return None
    if nxt == ANUSVARA:
        return "O"
    if nxt is None:
        return None  # word-final coda
    return "O"  # inherent (kept or deleted; adjacency uses inherent /ɔ/)


def _prev_vowel(word, i):
    """Vowel of the syllable before position i (for KO->K adjacency)."""
    j = i - 1
    while j >= 0:
        ch = word[j]
        if ch in VOWEL_SIGNS:
            return VOWEL_SIGNS[ch]
        if ch == DVISVARA:
            return "OI"
        if ch in INDEP_VOWELS:
            return INDEP_VOWELS[ch]
        if ch in CONSONANTS:
            return _syllable_vowel(word, j)
        j -= 1
    return None


def _ko_letter(word, i):
    """KO/KHO -> K next to /i/ or /u/ or when geminated, else X."""
    # Geminate: KO/KHO + virama + KO/KHO -> [kk]
    if i + 2 < len(word) and word[i + 1] in VIRAMAS and word[i + 2] in KO_LETTERS:
        return "K"
    if i >= 2 and word[i - 1] in VIRAMAS and word[i - 2] in KO_LETTERS:
        return "K"
    own = _syllable_vowel(word, i)
    if own in ("I", "U"):
        return "K"
    if _prev_vowel(word, i) in ("I", "U"):
        return "K"
    return "X"


def convert_word(word, report=None):
    """Convert one Nagri word (letters/signs only) to MIS Latin (uppercase)."""
    if report is not None and any(c in HIGH_TONE or c == "\u02bc" for c in word):
        report.tone_words.append(word)
    if word in EXCEPTIONS:
        if report is not None:
            report.exception_words.append(word)
            report.nagri_chars += len(word)
            report.converted += len(word)
        return EXCEPTIONS[word]

    out = []
    n = len(word)
    i = 0
    # Whether the previous syllable ended in a vowel sound (deletion
    # of a bare consonant's inherent vowel requires this context).
    prev_vowel = False
    while i < n:
        ch = word[i]
        if report is not None and _is_nagri(ch):
            report.nagri_chars += 1

        if ch in INDEP_VOWELS:
            out.append(INDEP_VOWELS[ch])
            prev_vowel = True
            if report is not None:
                report.converted += 1
            i += 1
            continue

        if ch == ANUSVARA:
            out.append("Z")
            prev_vowel = False
            if report is not None:
                report.converted += 1
            i += 1
            continue

        if ch == DVISVARA:
            # Dvisvara not attached to a consonant (rare): emit OI.
            out.append("OI")
            prev_vowel = True
            if report is not None:
                report.converted += 1
            i += 1
            continue

        if ch in VOWEL_SIGNS:
            # Stray vowel sign without a consonant (malformed): emit vowel.
            out.append(VOWEL_SIGNS[ch])
            prev_vowel = True
            if report is not None:
                report.converted += 1
            i += 1
            continue

        if ch in VIRAMAS:
            prev_vowel = False
            if report is not None:
                report.converted += 1
            i += 1
            continue

        if ch in CONSONANTS:
            letter = _ko_letter(word, i) if ch in KO_LETTERS else CONSONANTS[ch]
            nxt = word[i + 1] if i + 1 < n else None
            if nxt in VIRAMAS:
                out.append(letter)  # coda; virama consumed next iteration
                prev_vowel = False
                if report is not None:
                    report.converted += 1
                i += 1
                continue
            if nxt in VOWEL_SIGNS:
                out.append(letter + VOWEL_SIGNS[nxt])
                prev_vowel = True
                if report is not None:
                    report.converted += 2
                    report.nagri_chars += 1
                i += 2
                continue
            if nxt == DVISVARA:
                out.append(letter + "OI")
                prev_vowel = True
                if report is not None:
                    report.converted += 2
                    report.nagri_chars += 1
                i += 2
                continue
            if nxt == ANUSVARA:
                out.append(letter + "O")  # inherent kept before anusvara; Z next
                prev_vowel = True
                if report is not None:
                    report.converted += 1
                i += 1
                continue
            # Bare consonant: inherent /ɔ/ decision.
            if nxt is None:
                out.append(letter)  # word-final coda: inherent not pronounced
                prev_vowel = False
            elif nxt in INDEP_VOWELS:
                out.append(letter + "O")  # inherent kept before independent vowel
                prev_vowel = True
            elif nxt in CONSONANTS:
                nxt2 = word[i + 2] if i + 2 < n else None
                nxt_has_vowel = (
                    nxt2 in VOWEL_SIGNS or nxt2 == DVISVARA or nxt2 == ANUSVARA
                )
                delete = (
                    prev_vowel
                    and nxt_has_vowel
                    and ch not in NEVER_DELETE
                    and (nxt in DELETE_BEFORE or nxt == ch)
                )
                if delete:
                    out.append(letter)
                    prev_vowel = False
                else:
                    out.append(letter + "O")
                    prev_vowel = True
            else:
                out.append(letter + "O")
                prev_vowel = True
            if report is not None:
                report.converted += 1
            i += 1
            continue

        if ch in POETRY_MARKS:
            out.append(",")
            if report is not None:
                report.passthrough += 1
            i += 1
            continue

        # Unknown Nagri-block character: pass through, record.
        out.append(ch)
        if report is not None and _is_nagri(ch):
            report.unknown[ch] = report.unknown.get(ch, 0) + 1
        i += 1

    return "".join(out)


def _is_word_char(ch):
    return _is_nagri(ch) or ch in TONE_MARKS or ch in FORMATTING


def convert_text(text, report=None):
    """Convert Nagri text to MIS Latin. Non-Nagri text passes through,
    except Bengali digits (-> ASCII), dandas and ⁕ (-> .)."""
    text = unicodedata.normalize("NFC", text)
    out = []
    buf = []

    def flush():
        if buf:
            word = "".join(c for c in buf if c not in FORMATTING)
            if report is not None:
                report.tone_dropped += sum(1 for c in word if c in TONE_MARKS)
                report.words += 1
            word = "".join(c for c in word if c not in TONE_MARKS)
            out.append(convert_word(word, report))
            buf.clear()

    for ch in text:
        if _is_word_char(ch):
            buf.append(ch)
            continue
        flush()
        if ch in BENGALI_DIGITS:
            out.append(BENGALI_DIGITS[ch])
        elif ch in DANDAS or ch == FLOWER_MARK:
            out.append(".")
        elif ch in TONE_MARKS:
            if report is not None:
                report.tone_dropped += 1
        else:
            out.append(ch)
    flush()
    return "".join(out)


# --- MIS -> Nagri (reverse direction) ---------------------------------------
# Reverse conversion is necessarily lossy: MIS does not distinguish the
# Nagri tone pairs (low-tone letter is emitted), K and X both map to KO,
# S and C both to CO, F and P both to PO, J to JO, Q to RRO (MIS word-
# initial Q=/q/ has no Nagri letter), and word-initial Z=/ɐŋ/ maps to
# ꠀꠋ (which reads back as AZ). Medial MIS O is written as the inherent
# vowel (no sign); word-final pronounced O takes the OO sign.
MIS_CONS = {"X": "\ua807", "K": "\ua807", "G": "\ua809", "S": "\ua80c",
            "C": "\ua80c", "J": "\ua80e", "T": "\ua810", "D": "\ua812",
            "V": "\ua814", "W": "\ua816", "N": "\ua818", "F": "\ua819",
            "P": "\ua819", "B": "\ua81b", "M": "\ua81d", "R": "\ua81e",
            "L": "\ua81f", "Q": "\ua820", "Y": "\ua821", "H": "\ua822"}
MIS_VOWEL_LETTER = {"A": "\ua800", "I": "\ua801", "U": "\ua803",
                    "E": "\ua804", "O": "\ua805"}
MIS_VOWEL_SIGN = {"A": "\ua823", "I": "\ua824", "U": "\ua825",
                  "E": "\ua826", "O": "\ua827"}


def _mis_word_to_nagri(word):
    w = word.upper()
    out, i, n = [], 0, len(w)
    while i < n:
        ch = w[i]
        if ch == "Z":
            if i == 0:
                out.append("\ua800\ua80b")  # word-initial /ɐŋ/
            else:
                out.append(ANUSVARA)
            i += 1
        elif ch in MIS_VOWEL_LETTER:
            out.append(MIS_VOWEL_LETTER[ch])
            i += 1
            if ch == "O" and i < n and w[i] == "I":
                out.append(DVISVARA)
                i += 1
        elif ch in MIS_CONS:
            out.append(MIS_CONS[ch])
            i += 1
            vows = []
            while i < n and w[i] in MIS_VOWEL_LETTER:
                vows.append(w[i])
                i += 1
            if not vows:
                if i < n:  # coda before another consonant
                    out.append("\ua806")
                # word-final coda: bare consonant
            elif vows == ["O"]:
                if i >= n:  # word-final pronounced O needs the OO sign
                    out.append(MIS_VOWEL_SIGN["O"])
                # else inherent vowel (no sign)
            elif vows == ["O", "I"]:
                out.append(DVISVARA)
            else:
                out.append(MIS_VOWEL_SIGN[vows[0]])
                for v in vows[1:]:
                    out.append(DVISVARA if v == "I" else MIS_VOWEL_LETTER[v])
        else:
            out.append(ch)
            i += 1
    return "".join(out)


def mis_to_nagri(text):
    """Convert MIS Latin text to Sylheti Nagri."""
    return re.sub(r"[A-Za-z]+", lambda m: _mis_word_to_nagri(m.group()), text)


# --- Tests -----------------------------------------------------------------
# (Nagri, expected MIS, expected IPA of the MIS via latin_to_ipa rules)
TESTS = [
    ("ꠍꠤꠟꠐꠤ", "SILETI", "sileʈi"),          # Sylheti (exception: lexical /e/)
    ("ꠘꠣꠉꠞꠤ", "NAGRI", "nɐɡɾi"),           # Nagri (inherent deletion)
    ("ꠇꠝ꠆ꠟꠣ", "XOMLA", "xɔmlɐ"),           # orange
    ("ꠌꠤꠘ꠆ꠔꠣ", "SINVA", "sintɐ"),          # thought (MIS V=/t/)
    ("ꠟꠘ꠆ꠒꠘ", "LONDON", "lɔnɖɔn"),          # London (DDO=/ɖ/)
    ("ꠇꠣꠇꠂ", "XAXOI", "xɐxɔi"),             # comb
    ("ꠜꠂꠘ", "BOIN", "bɔin"),                 # sister
    ("ꠀꠋꠉꠥꠞ", "AZGUR", "ɐŋɡuɾ"),           # grape
    ("ꠙꠣꠟꠋ", "FALOZ", "fɐlɔŋ"),             # bedstead
    ("ꠇꠤꠀꠘꠧ", "KIANO", "kiɐnɔ"),           # where (KO->K before i)
    ("ꠑꠤꠇ", "TIK", "ʈik"),                   # right (KO->K after i)
    ("ꠌꠥꠈ", "SUK", "suk"),                   # anger (KHO->K after u)
    ("ꠖꠥꠗ", "WUW", "dud"),                   # milk
    ("ꠜꠣꠔ", "BAV", "bɐt"),                   # cooked rice
    ("ꠖꠤꠟ", "WIL", "dil"),                   # heart
    ("ꠉꠣꠅ", "GAO", "ɡɐɔ"),                   # village
    ("ꠘꠣꠞꠤꠅꠟ", "NARIOL", "nɐɾiɔl"),       # coconut
    ("ꠀꠁꠎ", "AIJ", "ɐidʒ"),                  # today
    ("ꠇꠥꠔ꠆ꠔꠣ", "KUVVA", "kuttɐ"),         # dog (geminate)
    ("ꠡꠝꠄ", "YOMOE", "ʃɔmɔe"),               # time
    ("ꠢꠇꠟ", "HOXOL", "hɔxɔl"),               # whole
    ("ꠄꠇ", "EX", "ex"),                       # one
    ("ꠙꠣꠌ", "FAS", "fɐs"),                   # five
    ("ꠎꠣꠟ", "JAL", "dʒɐl"),                  # net
    ("ꠏꠣꠟ", "JAL", "dʒɐl"),                  # spicy (tone merged)
    ("ꠈꠦꠎꠥꠞ", "XEJUR", "xedʒuɾ"),          # date
    ("ꠐꠦꠋꠉꠣ", "TEZGA", "ʈeŋɡɐ"),           # tangy
    ("ꠀꠍꠦ", "ASE", "ɐse"),                   # there is
    ("ꠟꠦꠈꠞꠣ", "LEXRA", "lexɾɐ"),           # writer (inherent deletion)
    ("ꠀꠇꠟ", "AXOL", "ɐxɔl"),                 # wisdom
    ("ꠛꠤꠀꠟ", "BIAL", "biɐl"),               # evening
    ("ꠍꠄ", "SOE", "sɔe"),                     # six (Nagri spelling; MIS corpus: SOI)
    ("ꠓꠣꠇꠣ", "WAKA", "dɐkɐ"),               # Dhaka (exception: his spelling; phonetic DAXA)
    ("ꠞꠇ꠆ꠔ", "ROXVO", "ɾɔxtɔ"),             # blood (exception: final inherent kept)
    ("ꠁꠌ꠆ꠍꠣ", "ICCA", "itʃtʃɐ"),          # desire (exception: geminate affricate)
    ("ꠘꠞꠝ", "NOROM", "nɔɾɔm"),               # soft
    ("ꠍꠤꠞꠂꠘ", "SIROIN", "siɾɔin"),         # comb
    ("ꠄꠇꠂꠡ", "EXOIY", "exɔiʃ"),             # twenty-one
    ("ꠃꠐ", "UT", "uʈ"),                       # camel
    ("ꠘꠃꠈ", "NOUK", "nɔuk"),                 # fingernail (KHO->K after u)
    ("ꠍꠤꠟꠦꠐ", "SILET", "sileʈ"),            # Sylhet (exception)
    ("ꠄꠇꠐꠣ", "EXTA", "exʈɐ"),               # one (inherent deletion before TTO)
    ("ꠖꠤꠘꠐꠣ", "WINTA", "dinʈɐ"),            # the day (inherent deletion)
    ("ꠝꠂꠝꠘꠡꠤꠋ", "MOIMONYIZ", "mɔimɔnʃiŋ"),  # Mymensingh (deletion before SO)
    ("ꠌꠤꠘꠘꠤꠔ", "SINNIV", "sinnit"),        # identified (geminate NO)
    ("ꠘꠖꠤꠞ", "NOWIR", "nɔdiɾ"),             # of the river (inherent kept before DO)
    ("ꠊꠠꠤ", "GOQI", "ɡɔɽi"),                 # clock (inherent kept before RRO)
    ("ꠒꠣꠇ꠆ꠔꠞ", "DAXVOR", "ɖɐxtɔɾ"),        # doctor
    ("ꠢꠥꠐꠇꠤ", "HUTKI", "huʈki"),            # dried fish (KO->K before i)
    ("ꠙꠘ꠆ꠒꠤꠔꠤ", "FONDIVI", "fɔnɖiti"),     # show off
    ("ꠌꠣꠘꠌꠠꠣ", "SANCOQA", "sɐntʃɔɽɐ"),    # pipistrelle (exception: tatsama)
    ("ꠛꠦꠘꠇ", "BEZK", "beŋk"),               # bank (exception: loanword)
    ("ꠛꠣꠋꠟꠣꠖꠦꠡ", "BAZLAWEY", "bɐŋlɐdeʃ"),  # Bangladesh (Nagri phonetics)
]

# MIS -> Nagri -> MIS round-trip identity (lossy cases excluded by design).
ROUNDTRIP = ["SILETI BASA", "SURMA NOWI", "KUSIARA NOWI", "SILET BIBAG",
             "SAH JALAL", "HAOQ", "MIS", "NAGRI", "MOIMONYIZ JILA"]


def _mis_ipa(mis_word):
    """MIS -> IPA using Mahbubul Alom's rules (mirrors latin_to_ipa.py)."""
    MAP = {"A": "ɐ", "B": "b", "C": "tʃ", "D": "ɖ", "E": "e", "F": "f",
           "G": "ɡ", "H": "h", "I": "i", "J": "dʒ", "K": "k", "L": "l",
           "M": "m", "N": "n", "O": "ɔ", "P": "p", "Q": "ɽ", "R": "ɾ",
           "S": "s", "T": "ʈ", "U": "u", "V": "t", "W": "d", "X": "x",
           "Y": "ʃ", "Z": "ŋ"}
    CONS = set("BCDFGHJKLMNPQRSTVWXYZ")
    w = mis_word.upper()
    ncons = sum(1 for c in w if c in CONS)
    out = []
    for i, ch in enumerate(w):
        if ch == "Q" and i == 0 and ncons > 1:
            out.append("q")
        elif ch == "Z" and i == 0:
            out.append("ɐŋ")
        elif ch in MAP:
            out.append(MAP[ch])
    return "".join(out)


def run_tests():
    failures = 0
    for nagri, expected_mis, expected_ipa in TESTS:
        got = convert_word(nagri)
        ipa = _mis_ipa(got)
        ok = got == expected_mis and ipa == expected_ipa
        if not ok:
            failures += 1
        print(f"{'PASS' if ok else 'FAIL'}  {nagri} -> {got} (expected {expected_mis})"
              f"  IPA {ipa} (expected {expected_ipa})")
    print(f"\n{len(TESTS) - failures}/{len(TESTS)} Nagri->MIS tests passed")
    rt_failures = 0
    for mis in ROUNDTRIP:
        back = convert_text(mis_to_nagri(mis))
        ok = back == mis
        if not ok:
            rt_failures += 1
        print(f"{'PASS' if ok else 'FAIL'}  round-trip {mis} -> {mis_to_nagri(mis)} -> {back}")
    print(f"{len(ROUNDTRIP) - rt_failures}/{len(ROUNDTRIP)} round-trip tests passed")
    return failures + rt_failures


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--test" in args:
        sys.exit(1 if run_tests() else 0)
    report = Report() if "--report" in args else None
    reverse = "--reverse" in args
    args = [a for a in args if a not in ("--report", "--reverse")]
    text = " ".join(args) if args else sys.stdin.read()
    if reverse:
        print(mis_to_nagri(text))
        sys.exit(0)
    print(convert_text(text, report))
    if report is not None:
        print("\n--- conversion report ---", file=sys.stderr)
        print(report.summary(), file=sys.stderr)
