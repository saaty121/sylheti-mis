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

## Usage in language data

MIS Latin is used for Sylheti (syl_Latn) in Meta's BOUQuET dataset contributions. A proposal to add a Latin variant (syl-latn) with automatic conversion to the Sylheti Wikipedia is under community discussion.

## License

Rules and documentation: CC BY 4.0 (attribution: Mahbubul Alom). Code: MIT.
