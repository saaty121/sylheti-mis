# Modern International Sylheti (MIS) — Spelling & Pronunciation Rules

**Author:** Mahbubul Alom, Sylheti language researcher
**Standard:** Modern International Sylheti (MIS) / Modern Standard Sylheti (MSS)
**Main reference:** Mahbubul Alom, *Sylheti Spelling and Pronunciation Rules* — https://www.scribd.com/document/1031238071/Sylheti-Spelling-and-Pronunciation-Rules-By-Mahbubul-Alom
**Dataset:** https://huggingface.co/datasets/mahbubslt/sylheti-mis
**Converter app:** https://saaty121.github.io/sylheti-mis/transliterate.html

MIS is a Latin-script orthography for the Sylheti language (ISO 639-3: syl). It is fully deterministic: every Latin letter has exactly one IPA value, there are no digraphs, and pronunciation can be derived mechanically from spelling. This makes MIS suitable for language technology (TTS, ASR, machine translation), teaching, and script conversion.

## Letter table — all scripts

Author's correspondence tables: MIS Latin ↔ IPA ↔ Bengali ↔ Sylheti Nagri
(Bengali table updated 20 December 2026; Nagri tables 23 December 2026).
The first-listed form is the conversion default; the other forms are
recognised on input.

| MIS | Letter name | IPA | Bengali | Nagri |
|---|---|---|---|---|
| A | /ɐ/ | /ɐ/ | আ, া | ꠀ, ꠣ |
| B | /be/ | /b/ | ব, ভ | ꠛ, ꠜ |
| C | /tʃi/ | /tʃ/ | চ | ꠌ |
| D | /ɖɐ/ | /ɖ/ | ড, ঢ | ꠒ, ꠓ |
| E | /e/ | /e/ | এ, ে | ꠄ, ꠦ |
| F | /fe/ | /f/ | ফ | ꠚ |
| G | /ɡi/ | /ɡ/ | গ, ঘ | ꠉ, ꠊ |
| H | /hɐ/ | /h/ | হ | ꠢ |
| I | /i/ | /i/ | ই, ি, ঈ, ী | ꠁ, ꠤ |
| J | /dʒe/ | /dʒ/ | জ, ঝ, য | ꠎ, ꠏ |
| K | /kɔ/ | /k/ | ক | ꠇ |
| L | /li/ | /l/ | ল | ꠟ |
| M | /mu/ | /m/ | ম | ꠝ |
| N | /ni/ | /n/ | ন, ণ, ঞ, ঁ | ꠘ |
| O | /ɔ/ | /ɔ/ | ও, ো, য়ো | ꠅ, ꠧ |
| P | /pi/ | /p/ | প | ꠙ |
| Q | /ɽɐi/ | /ɽ/ | ড়, ঢ় | ꠠ |
| R | /ɾe/ | /ɾ/ | র | ꠞ |
| S | /si/ | /s/ | ছ, স | ꠍ |
| T | /ʈɐ/ | /ʈ/ | ট, ঠ | ꠐ, ꠑ |
| U | /u/ | /u/ | উ, ু, ঊ, ূ | ꠃ, ꠥ |
| V | /ti/ | /t/ | ত, থ, ৎ | ꠔ, ꠕ |
| W | /du/ | /d/ | দ, ধ | ꠖ, ꠗ |
| X | /xɐ/ | /x/ | খ | ꠈ |
| Y | /ʃi/ | /ʃ/ | শ, ষ, স | ꠡ |
| Z | /ɐŋ/ | /ŋ/ | ং, ঙ | ꠋ |
| Oi | — | /ɔi/ | ঐ, ৈ | ꠂ, ꠅꠤ |

Vowel sequences are read letter by letter: AI=/ɐi/, OI=/ɔi/, AO=/ɐɔ/, AU=/ɐu/, OU=/ɔu/, IO=/iɔ/.
ꠂ is only ঐ/ৈ (Oi); Ai writes ꠣꠁ.

Special Bengali correspondences: Ri — রি, ঋ, ৃ (Rin ঋণ, Mrivvu মৃত্যু) ·
Ae — আয়, ায় (Jae জায়) · Ea — য়া (Noea নয়া) · Ia — ইয়া (Baia ভাইয়া) ·
Kk — ক্ক, ক্ষা (Yikka শিক্ষা) · Gg — গ্গ, জ্ঞ (Biggan বিজ্ঞান) ·
Jj — য্য (Yaijjo সাইয্য) · Eo — এয়ো (Maeo মায়ো).

## Exceptions

- **Q**: /q/ word-initially when followed by multiple consonants (Quran=/quɾɐn/, Qaem=/qɐem/); otherwise /ɽ/ (Qai=/ɽɐi/, Qu=/ɽu/).
- **Z**: /ɐŋ/ word-initially (Zti=/ɐŋʈi/); otherwise /ŋ/.
- Sylheti খ is X=/x/ (like Arabic خ), unaspirated. Sylheti ছ is /s/, spelled S (SA "tea", MAS "fish").
- Dental ত=/t/ is V, retroflex ট=/ʈ/ is T; dental দ=/d/ is W, retroflex ড=/ɖ/ is D; শ=/ʃ/ is Y.
- Tone: MIS has no tone marks; the ten Sylheti Nagri high-tone letters merge into single MIS letters, with tone recovered from context.

## Examples

Haflozg=/hɐflɔŋɡ/ · bajaror=/bɐdʒɐɾɔɾ/ · boqo=/bɔɽɔ/ · cotpotir=/tʃɔʈpɔʈiɾ/ · wukano=/dukɐnɔ/ · yovex=/ʃɔtex/ · dim=/ɖim/ · ase=/ɐse/ · Bidio=/biɖiɔ/ · Jebra=/dʒebɾɐ/ · Gojob=/ɡɔdʒɔb/ · Hawis=/hɐdis/ · Mulla=/mullɐ/ · Mula=/mulɐ/

## Contents of this package

- `mis_ipa.py` — MIS Latin ↔ IPA.
- `mis_bengali.py` — MIS Latin ↔ Bengali script (author's correspondence table, updated 20 December 2026).
- `mis_nagri.py` — MIS Latin ↔ Sylheti Nagri (author's Syl-latn ↔ Syl-nagri table, 23 December 2026: K ꠇ, X ꠈ, C ꠌ, S ꠍ, F ꠚ, P ꠙ, Oi ꠂ/ꠅꠤ).
- `bengali_nagri.py` — Bengali script ↔ Sylheti Nagri, through MIS (author's Nagri → Bengali table, 23 December 2026).
- `nagri_to_mis.py` — corpus converter for existing Nagri texts (e.g. Sylheti Wikipedia) → MIS, with inherent-vowel and tone-merger handling (53/53 unit tests; 99.5% rule coverage on three pilot Wikipedia articles).
- `CONVERSION-TABLE.md` — full Nagri→IPA→MIS conversion table, rules, decision log, and Wikimedia Language Converter mapping (syl-sylo / syl-latn).
- `transliterate.html` — four-way converter web app (MIS ↔ IPA ↔ Bengali ↔ Nagri): https://saaty121.github.io/sylheti-mis/transliterate.html

## Usage in language data

MIS Latin is used for Sylheti (syl_Latn) in Meta's BOUQuET dataset contributions. A proposal to add a Latin variant (syl-latn) with automatic conversion to the Sylheti Wikipedia is under community discussion.

## License

Rules and documentation: CC BY 4.0 (attribution: Mahbubul Alom). Code: MIT.
