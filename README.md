# Modern International Sylheti (MIS) — Spelling & Pronunciation Rules

**Author:** Mahbubul Alom, Sylheti language researcher
**Standard:** Modern International Sylheti (MIS) / Modern Standard Sylheti (MSS)
**Reference page:** https://syl.wikipedia.org/wiki/User:Mahbubslt/Modern_International_Sylheti_(MIS)
**Full rules document (PDF):** https://www.scribd.com/document/1031238071/Sylheti-Spelling-and-Pronunciation-Rules-By-Mahbubul-Alom

MIS is a Latin-script orthography for the Sylheti language (ISO 639-3: syl). It is fully deterministic: every Latin letter has exactly one IPA value, there are no digraphs, and pronunciation can be derived mechanically from spelling. This makes MIS suitable for language technology (TTS, ASR, machine translation), teaching, and script conversion.

## Letter table

| Letter | IPA | Letter | IPA | Letter | IPA |
|---|---|---|---|---|---|
| A | /ɐ/ | J | /dʒ/ | S | /s/ |
| B | /b/ | K | /k/ | T | /ʈ/ |
| C | /tʃ/ | L | /l/ | U | /u/ |
| D | /ɖ/ | M | /m/ | V | /t/ |
| E | /e/ | N | /n/ | W | /d/ |
| F | /f/ | O | /ɔ/ | X | /x/ |
| G | /ɡ/ | P | /p/ | Y | /ʃ/ |
| H | /h/ | Q | /ɽ/ | Z | /ŋ/ |
| I | /i/ | R | /ɾ/ | | |

Vowel sequences are read letter by letter: AI=/ɐi/, OI=/ɔi/, AO=/ɐɔ/, AU=/ɐu/, OU=/ɔu/, IO=/iɔ/.

## Exceptions

- **Q**: /q/ word-initially when followed by multiple consonants (Quran=/quɾɐn/, Qaem=/qɐem/); otherwise /ɽ/ (Qai=/ɽɐi/, Qu=/ɽu/).
- **Z**: /ɐŋ/ word-initially (Zti=/ɐŋʈi/); otherwise /ŋ/.
- Sylheti খ is X=/x/ (like Arabic خ), unaspirated. Sylheti ছ is /s/, spelled S (SA "tea", MAS "fish").
- Dental ত=/t/ is V, retroflex ট=/ʈ/ is T; dental দ=/d/ is W, retroflex ড=/ɖ/ is D; শ=/ʃ/ is Y.
- Tone: MIS has no tone marks; the ten Sylheti Nagri high-tone letters merge into single MIS letters, with tone recovered from context.

## Examples

Haflozg=/hɐflɔŋɡ/ · bajaror=/bɐdʒɐɾɔɾ/ · boqo=/bɔɽɔ/ · cotpotir=/tʃɔʈpɔʈiɾ/ · wukano=/dukɐnɔ/ · yovex=/ʃɔtex/ · dim=/ɖim/ · ase=/ɐse/ · Bidio=/biɖiɔ/ · Jebra=/dʒebɾɐ/ · Gojob=/ɡɔdʒɔb/ · Hawis=/hɐdis/ · Mulla=/mullɐ/ · Mula=/mulɐ/

## Contents of this package

- `nagri_to_mis.py` — bidirectional Sylheti Nagri ↔ MIS converter (53/53 unit tests; 99.5% rule coverage on three pilot Wikipedia articles).
- `CONVERSION-TABLE.md` — full Nagri→IPA→MIS conversion table, rules, decision log, and Wikimedia Language Converter mapping (syl-sylo / syl-latn).

## Transliteration system

Convert between MIS Latin, IPA, Bengali script, and Sylheti Nagri — every direction passes through MIS, the reference form:

- **Live demo / installable app:** https://saaty121.github.io/sylheti-mis/transliterate.html — type in any one of MIS Latin, IPA, Bengali, or Nagri and get the other three instantly. On a phone, use the browser menu "Add to Home screen" / "Install app" to install it; it then works offline.
- `python3 mis_ipa.py "VUMI KILAN ASO?"` → tumi kilɐn ɐsɔ? (MIS → IPA)
- `python3 mis_ipa.py --to-mis "/tumi kilɐn ɐsɔ/"` → VUMI KILAN ASO? (IPA → MIS)
- `python3 mis_bengali.py "VUMI KILAN ASO?"` → তুমি কিলান আসো? (MIS → Bengali, exact)
- `python3 mis_bengali.py --to-mis "তুমি কিলান আসো?"` → VUMI KILAN ASO? (Bengali → MIS, best effort)
- `python3 nagri_to_mis.py --reverse "VUMI KILAN ASO?"` → ꠔꠥꠝꠤ ꠇꠤꠟꠣꠘ ꠀꠌꠧ? (MIS → Nagri)
- `python3 nagri_to_mis.py "ꠔꠥꠝꠤ ꠇꠤꠟꠣꠘ ꠀꠌꠧ?"` → VUMI KILAN ASO? (Nagri → MIS)
- Hub functions in mis_ipa.py: bengali_to_ipa, ipa_to_bengali, nagri_to_ipa, ipa_to_nagri, bengali_to_nagri, nagri_to_bengali.

Conversion is phonetic (letter-by-letter per MIS), so output can differ from conventional spellings (e.g. KUB → কুব, not খুব). Nagri tone pairs merge in MIS (no tone marks).

## Bengali correspondences

The author's Bengali-script equivalents for MIS letters (the converter follows this table; the first-listed form is the default output, variants are recognised on input):

| MIS | Bengali | MIS | Bengali |
|---|---|---|---|
| A | আ, া | N | ন, ণ, ঞ, ঁ |
| B | ব, ভ | O | ও, ো |
| C | চ | P | প |
| D | ড, ঢ | Q | ড়, ঢ়, ক্ব (word-initial with another consonant) |
| E | এ, ে | R | র |
| F | ফ | S | ছ, স (/s/) |
| G | গ, ঘ | T | ট, ঠ |
| H | হ | U | উ, ু, ঊ, ূ |
| I | ই, ি, ঈ, ী | V | ত, থ, ৎ |
| J | জ, ঝ, য | W | দ, ধ |
| K | ক | X | খ |
| L | ল | Y | শ, ষ, স |
| M | ম | Z | ং, ঙ |

Special combinations: Ri ঋ/ৃ (Rin ঋণ, Mrivvu মৃত্যু); Ae আয়/ায় (Jae জায়); Ea য়া (Noea নয়া); Ia ইয়া (Baia ভাইয়া); Kk ক্ক/ক্ষা (Yikka শিক্ষা); Gg গ্গ/জ্ঞ (Biggan বিজ্ঞান); Jj য্য (Yaijjo শাইয্যো).

## Usage in language data

MIS Latin is used for Sylheti (syl_Latn) in Meta's BOUQuET dataset contributions. A proposal to add a Latin variant (syl-latn) with automatic conversion to the Sylheti Wikipedia is under community discussion.

## License

Rules and documentation: CC BY 4.0 (attribution: Mahbubul Alom). Code: MIT.
