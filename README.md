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

| MIS | IPA | IPA name | Bengali | Nagri |
|---|---|---|---|---|
| A | /ɐ/ | near-open central vowel | আ, া | ꠀ, ꠣ |
| B | /b/ | voiced bilabial plosive | ব, ভ | ꠛ, ꠜ |
| C | /tʃ/ | voiceless postalveolar affricate | চ | ꠌ |
| D | /ɖ/ | voiced retroflex plosive | ড, ঢ | ꠒ, ꠓ |
| E | /e/ | close-mid front vowel | এ, ে | ꠄ, ꠦ |
| F | /f/ | voiceless labiodental fricative | ফ | ꠚ |
| G | /ɡ/ | voiced velar plosive | গ, ঘ | ꠉ, ꠊ |
| H | /h/ | voiceless glottal fricative | হ | ꠢ |
| I | /i/ | close front vowel | ই, ি, ঈ, ী | ꠁ, ꠤ |
| J | /dʒ/ | voiced postalveolar affricate | জ, ঝ, য | ꠎ, ꠏ |
| K | /k/ | voiceless velar plosive | ক | ꠇ |
| L | /l/ | alveolar lateral approximant | ল | ꠟ |
| M | /m/ | bilabial nasal | ম | ꠝ |
| N | /n/ | alveolar nasal | ন, ণ, ঞ, ঁ | ꠘ |
| O | /ɔ/ | open-mid back rounded vowel | ও, ো, য়ো | ꠅ, ꠧ |
| P | /p/ | voiceless bilabial plosive | প | ꠙ |
| Q | /ɽ/ | retroflex flap | ড়, ঢ় | ꠠ |
| R | /ɾ/ | alveolar tap | র | ꠞ |
| S | /s/ | voiceless alveolar fricative | ছ, স | ꠍ |
| T | /ʈ/ | voiceless retroflex plosive | ট, ঠ | ꠐ, ꠑ |
| U | /u/ | close back rounded vowel | উ, ু, ঊ, ূ | ꠃ, ꠥ |
| V | /t/ | voiceless dental plosive | ত, থ, ৎ | ꠔ, ꠕ |
| W | /d/ | voiced dental plosive | দ, ধ | ꠖ, ꠗ |
| X | /x/ | voiceless velar fricative | খ | ꠈ |
| Y | /ʃ/ | voiceless postalveolar fricative | শ, ষ, স | ꠡ |
| Z | /ŋ/ | velar nasal | ং, ঙ | ꠋ |
| Oi | /ɔi/ | open-mid back rounded diphthong | ঐ, ৈ | ꠂ, ꠅꠤ |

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
