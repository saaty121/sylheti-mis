# Sylheti Nagri → MIS Latin Conversion Table

Evidence document for a Wikimedia **Language Converter** proposal: a `syl-latn`
variant on syl.wikipedia.org (Sylheti Wikipedia, Nagri script since
25 February 2025, ~1,264 articles) that renders existing Nagri articles in
MIS (Modern International Sylheti) Latin orthography by Mahbubul Alom.

Prepared 19 December 2026. Companion files in this folder:

- `nagri_to_mis.py` — reference converter (Nagri→MIS and MIS→Nagri), 53 unit
  tests + 9 round-trip tests, all passing (`python3 nagri_to_mis.py --test`)
- `run_pilots.py` — regenerates the pilot conversions
- `pilots/pilot-1-taka.md`, `pilots/pilot-2-mymensingh-division.md`,
  `pilots/pilot-3-victory-day.md` — side-by-side conversions of three real
  syl.wikipedia.org articles with coverage statistics

Sources: Syloti Nagri character database (r12a,
<https://r12a.github.io/scripts/sylo/syl-characters.html>), Unicode block
U+A800–U+A82F, MIS/MSS *Sylheti Spelling and Pronunciation Rules*
(Mahbubul Alom), and article text from syl.wikipedia.org (CC BY-SA 4.0).

MIS letter values (letter-by-letter, no digraphs):
A=/ɐ/ B=/b/ C=/tʃ/ D=/ɖ/ E=/e/ F=/f/ G=/ɡ/ H=/h/ I=/i/ J=/dʒ/ K=/k/ L=/l/
M=/m/ N=/n/ O=/ɔ/ P=/p/ Q=/ɽ/ R=/ɾ/ S=/s/ T=/ʈ/ U=/u/ V=/t/ W=/d/ X=/x/
Y=/ʃ/ Z=/ŋ/; Q=/q/ word-initially in multi-consonant words, Z=/ɐŋ/
word-initially. Vowel sequences are read letter by letter.

---

## 1. Nagri inventory and conversion table

Syloti Nagri (U+A800–U+A82F) has 44 assigned characters: 5 independent
vowels, 1 diphthong sign (dvisvara), 5 vowel signs, 27 consonants,
anusvara, 2 viramas (hasanta + alternate hasanta), and 4 poetry marks.
It has no digits of its own (Bengali digits are used) and no nukta.

### 1.1 Vowels and vowel signs

| Nagri | Code | Name | IPA (Sylheti) | MIS |
|---|---|---|---|---|
| ꠀ | U+A800 | LETTER A | /a/ | A |
| ꠁ | U+A801 | LETTER I | /i/ | I |
| ꠃ | U+A803 | LETTER U | /u~ʊ/ | U |
| ꠄ | U+A804 | LETTER E | /e~æ~ɛ/ | E |
| ꠅ | U+A805 | LETTER O | /ɔ~o/ | O |
| ꠂ | U+A802 | SIGN DVISVARA | /ɔi/ | OI |
| ꠣ | U+A823 | VOWEL SIGN A | /a/ | A |
| ꠤ | U+A824 | VOWEL SIGN I | /i/ | I |
| ꠥ | U+A825 | VOWEL SIGN U | /u~ʊ/ | U |
| ꠦ | U+A826 | VOWEL SIGN E | /e~æ~ɛ/ | E |
| ꠧ | U+A827 | VOWEL SIGN OO | /ɔ/ | O |
| (inherent) | — | inherent vowel of consonants | /ɔ/ | O (see §2.1) |

Vowel sign OO (ꠧ) is explicit /ɔ/: r12a notes it "indicates that the
word-final consonant is not a coda" — i.e. a pronounced final /ɔ/ is
written with this sign, while a bare word-final consonant is a coda.

### 1.2 Consonants

Historically aspirated letters are deaspirated in Sylheti; the aspiration
survives as **high tone** on the following vowel. Ten letters carry high
tone (marked †); MIS has no tone mark, so each merges with its plain
partner (see §4.1).

| Nagri | Code | Name | IPA | MIS | Notes |
|---|---|---|---|---|---|
| ꠇ | U+A807 | KO | /x/, [k] next to /i,u/ or geminated | X / K | context rule §2.3 |
| ꠈ | U+A808 | KHO † | /x/ high tone, [k] in same contexts | X / K | tone lost |
| ꠉ | U+A809 | GO | /ɡ/ | G | |
| ꠊ | U+A80A | GHO † | /ɡ/ high tone | G | tone lost |
| ꠌ | U+A80C | CO | /s~tʃ/ | S | /tʃ/ in tatsama words → exception list (§4.3); C is Mahbubul Alom's open S-vs-C choice |
| ꠍ | U+A80D | CHO † | /s~tʃ/ high tone | S | tone lost |
| ꠎ | U+A80E | JO | /z~dʒ/ | J | MIS has no /z/ letter |
| ꠏ | U+A80F | JHO † | /z~dʒ/ high tone | J | tone lost |
| ꠐ | U+A810 | TTO | /ʈ/ | T | |
| ꠑ | U+A811 | TTHO † | /ʈ/ high tone | T | tone lost |
| ꠒ | U+A812 | DDO | /ɖ/ | D | |
| ꠓ | U+A813 | DDHO † | /ɖ/ high tone | D | tone lost |
| ꠔ | U+A814 | TO | /t̪/ | V | dental |
| ꠕ | U+A815 | THO † | /t̪/ high tone | V | tone lost |
| ꠖ | U+A816 | DO | /d̪/ | W | dental |
| ꠗ | U+A817 | DHO † | /d̪/ high tone | W | tone lost |
| ꠘ | U+A818 | NO | /n/ | N | |
| ꠙ | U+A819 | PO | /ɸ~f~p/ | F | /p/ in some loans → P by exception (§4.4) |
| ꠚ | U+A81A | PHO † | /ɸ~f/ high tone | F | tone lost |
| ꠛ | U+A81B | BO | /b/ | B | |
| ꠜ | U+A81C | BHO † | /b/ high tone | B | tone lost |
| ꠝ | U+A81D | MO | /m/ | M | |
| ꠞ | U+A81E | RO | /ɾ/ | R | |
| ꠟ | U+A81F | LO | /l/ | L | |
| ꠠ | U+A820 | RRO | /ɽ/ | Q | word-initial Q reads /q/ in MIS (§4.5) |
| ꠡ | U+A821 | SO | /ʃ/ | Y | |
| ꠢ | U+A822 | HO | /ɦ/ | H | |

### 1.3 Other characters

| Nagri | Code | Function | MIS handling |
|---|---|---|---|
| ꠋ | U+A80B | ANUSVARA, coda /ŋ/ | Z |
| ꠆ | U+A806 | HASANTA (virama): kills inherent vowel, forms clusters/codas | (no letter; consonant becomes coda) |
| ꠬ | U+A82C | ALTERNATE HASANTA | same as hasanta |
| ꠨–꠫ | U+A828–A82B | POETRY MARKS 1–4 | "," (separator; counted as passthrough in reports) |
| ʼ | U+02BC | tone apostrophe (high tone where no tone letter exists) | dropped (tone loss, counted) |
| ০–৯ | U+09E6–09EF | Bengali digits (Nagri has none) | 0–9 |
| । / ॥ | U+0964/0965 | danda / double danda | "." |
| ⁕ | U+2055 | flower punctuation (used as full stop on sylwiki) | "." |
| ৳ | U+09F3 | taka sign | passed through unchanged |

Characters with no clean MIS equivalent: the ten high-tone letters (tone
merger), JO/JHO /z/ allophone (merged into J=/dʒ/), PO /p/ allophone in
loans, CO/CHO /tʃ/ allophone in tatsama words, and RRO word-initially
(MIS Q=/q/ there). All are handled by rule + exception list, §4.

---

## 2. Conversion rules

### 2.1 Inherent vowel

Every Nagri consonant carries inherent /ɔ/ unless a vowel sign, dvisvara,
or virama says otherwise. Conversion:

- consonant + vowel sign → consonant letter + sign's vowel (ꠇꠣ → XA)
- consonant + dvisvara → letter + OI (ꠇꠣꠇꠂ → XAXOI)
- consonant + hasanta → coda letter only (ꠇꠝ꠆ꠟꠣ → XOMLA)
- consonant + anusvara → letter + O, then Z (ꠀꠋꠉꠥꠞ → AZGUR)
- word-final bare consonant → coda letter only (ꠢꠇꠟ → HOXOL);
  pronounced final /ɔ/ is written with sign OO in Nagri and converts to O
  (ꠇꠤꠀꠘꠧ → KIANO)
- bare consonant before an independent vowel → inherent kept
  (ꠡꠝꠄ → YOMOE)
- bare consonant before another bare consonant that is itself a coda
  (word-final or hasanta) → inherent kept (ꠀꠇꠟꠖꠣꠔ → AXOLWAV)

### 2.2 Inherent-vowel deletion (no hasanta)

Sylheti, like Bengali, deletes the inherent vowel of a bare medial
consonant in some contexts even without hasanta. The rule implemented
(fitted to r12a transcriptions and sylwiki pilot words):

> Delete the inherent /ɔ/ of a bare consonant C1 when **all** hold:
> the previous syllable ended in a vowel sound; C1 is not LO, RO, or MO;
> the next consonant C2 carries an explicit vowel (vowel sign, dvisvara,
> or anusvara); and C2 is one of RO, TTO, TTHO, CO, CHO, JO, JHO, SO,
> KO, KHO — or C2 is the same letter as C1 (geminate formation).
> After a deletion, the following consonant cannot itself delete
> (its left context is no longer a vowel).

Attested deletions: ꠘꠣꠉꠞꠤ naɡɾi → NAGRI; ꠟꠦꠈꠞꠣ lexɾa → LEXRA;
ꠖꠦꠈꠞꠣ d̪exɾa; ꠄꠇꠐꠣ exʈa → EXTA; ꠖꠤꠘꠐꠣ dinʈa → WINTA;
ꠝꠂꠝꠘꠡꠤꠋ mɔimɔnʃiŋ → MOIMONYIZ; ꠌꠤꠘꠘꠤꠔ sinnito → SINNIV;
ꠃꠖꠎꠣꠙꠘ udʒapon → UWJAFON; ꠢꠥꠐꠇꠤ ɦuʈki → HUTKI.
Attested retentions the rule preserves: ꠍꠤꠟꠐꠤ (LO never deletes;
lexical /e/ → SILETI by exception); ꠘꠖꠤꠞ nɔdiɾ → NOWIR (before DO);
ꠊꠠꠤ ɡɔ́ɽi → GOQI (before RRO); ꠡꠣꠗꠤꠘꠔꠣꠞ → YAWINOVAR (before TO);
ꠀꠔ꠆ꠝꠡꠝꠞ꠆ꠙꠘ (MO never deletes).

Deletion is partly lexical in Sylheti/Bengali; the converter flags every
word where the rule applied or narrowly did not (§6), and residual cases
go to the exception list (§4.2).

### 2.3 KO/KHO → K or X

KO/KHO are /x/ in most onsets, realized [k] "before or after i or u, or
when geminated" (r12a). The converter emits K when the consonant's own
vowel (sign, dvisvara, or inherent) or the previous syllable's vowel is
I or U, or when KO/KHO is geminated across a hasanta; otherwise X.
Examples: ꠇꠤꠀꠘꠧ kianɔ → KIANO; ꠑꠤꠇ ʈík → TIK; ꠌꠥꠈ sʊk → SUK;
ꠇꠥꠔ꠆ꠔꠣ kutta → KUVVA; ꠇꠝ꠆ꠟꠣ xɔmla → XOMLA; ꠞꠇ꠆ꠔ ɾɔxt̪ɔ → ROXVO.

### 2.4 Clusters, geminates, vowel sequences

Hasanta clusters convert letter by letter (ꠝꠥꠖ꠆ꠞꠣ → MUWRA). Geminates
keep both letters (ꠡꠤꠇ꠆ꠇꠤ → YIKKI; ꠚꠔ꠆ꠔꠦꠈ → FOVVEX). Independent vowels
after consonants keep their letter (ꠉꠣꠅ ɡaʊ → GAO; ꠘꠣꠞꠤꠅꠟ → NARIOL),
matching MIS letter-by-letter reading. Latin-script text already in an
article (e.g. "BDT") passes through unchanged; output is uppercase MIS.

### 2.5 Reverse direction (MIS → Nagri)

`mis_to_nagri()` maps each MIS consonant to its low-tone Nagri letter
(X/K→KO, S/C→CO, F/P→PO, J→JO, Q→RRO, …), writes medial O as the
inherent vowel (no sign) and word-final pronounced O with sign OO, OI
after a consonant as dvisvara, codas with hasanta, Z as anusvara
(word-initial Z=/ɐŋ/ as ꠀꠋ). It is lossy by design (tone, K/X, S/C, F/P
distinctions collapse). Round-trip MIS→Nagri→MIS is exact for the test
titles (SILETI BASA, SURMA NOWI, KUSIARA NOWI, SILET BIBAG, SAH JALAL,
HAOQ, MIS, NAGRI, MOIMONYIZ JILA).

---

## 3. Decision log

- **D1. CO/CHO → S** (not C). Sylheti চ is deaffricated /s/ in native
  words; Mahbubul Alom's corpus spells চ-words with S (SA, MAS). His
  S-vs-C choice is still open; switching is a one-row table change plus
  exception-list review. Tatsama /tʃ/ words (ICCA, SANCOQA) are
  exceptions either way.
- **D2. JO/JHO → J.** Nagri JO is /z~dʒ/; MIS has only J=/dʒ/. The /z/
  allophone (e.g. ꠎꠣꠟ zal) merges into J. Documented loss.
- **D3. PO/PHO → F by default.** Sylheti প is normally /ɸ~f/; /p/ occurs
  in loans (e.g. proper names). Loans needing P go to the exception list.
- **D4. Tone merger accepted.** MIS has no tone mark; the ten high-tone
  letters merge with their partners and U+02BC is dropped. The converter
  reports every affected word so the loss is measurable (§6: 56 of 208
  pilot word tokens, 26.9%). Whether MIS later adds a tone mark is
  Mahbubul Alom's decision; the proposal must state the loss plainly.
- **D5. Inherent vowel written O**, deleted word-finally and by the
  §2.2 rule; OO sign → O. Lexical exceptions (SILETI, ROXVO) override.
- **D6. Anusvara → Z** (MIS Z=/ŋ/), including before velars where Nagri
  spelling is phonetic (ꠛꠣꠋꠟꠣꠖꠦꠡ → BAZLAWEY). Mahbubul Alom's
  conventional spelling BANGLAWES is an exception-family candidate (§4.6).
- **D7. Dvisvara → OI**, read as two MIS letters /ɔi/, matching MIS
  letter-by-letter vowel sequences.
- **D8. Poetry marks → ","**; danda/double danda/⁕ → "."; Bengali digits
  → ASCII digits; ৳ and other symbols pass through.
- **D9. Unknown Nagri-block characters** pass through unchanged and are
  reported (never crash); Latin and other scripts pass through.
- **D10. Proper names** convert by the same phonetic rules (LONDON,
  MOIMONYIZ, DIYEMBOR); conventional MIS spellings that differ (WAKA for
  Dhaka, BANGLAWES) are exception-list entries, exactly as other
  Wikimedia converters handle name exceptions.

---

## 4. Ambiguities and exception strategy

### 4.1 Tone (largest information loss)
Ten Nagri letters + U+02BC mark high tone; MIS cannot represent it.
Minimal pairs collapse (ꠎꠣꠟ zal "net" and ꠏꠣꠟ zál "spicy" both → JAL).
In the pilots, 26.9% of word tokens lose tone. Mitigation options for
the proposal: (a) accept and document (current MIS), (b) Mahbubul Alom
adds an optional tone mark to MIS later — the converter table then gains
one column. The Nagri community should be told explicitly; this is the
most sensitive point of the proposal.

### 4.2 Inherent-vowel deletion residue
The §2.2 rule covers the attested patterns, but Sylheti deletion has a
lexical residue (tatsama retention, clitic boundaries). Strategy, as in
other MediaWiki converters: rule first, then a growing word-level
exception list fed by reviewer flags. The converter flags both
"deleted — check retention" and "kept — check deletion" words (§6:
15 flagged words across 208 pilot tokens).

### 4.3 Tatsama affricates
CO/CHO geminates and some tatsama words keep /tʃ/: ꠁꠌ꠆ꠍꠣ itʃtʃa →
ICCA, ꠌꠣꠘꠌꠠꠣ santʃɔɽa → SANCOQA (both seeded as exceptions from
r12a transcriptions). Geminate CO/CHO words are auto-flagged.

### 4.4 /p/ loans and spelled-without-anusvara loans
PO defaults to F; loans pronounced /p/ need P exceptions. Loanwords may
also be spelled in Nagri without anusvara: ꠛꠦꠘꠇ "bank" /bɛŋk/ → BEZK
(exception; rule alone gives BENOX).

### 4.5 Q and Z edge cases
RRO → Q everywhere; word-initial RRO in a multi-consonant word would be
read /q/ by MIS rules, so RRO-initial words are flagged (none in pilots;
RRO is rare word-initially). Word-initial Z=/ɐŋ/ never arises from Nagri
input (anusvara is a coda sign); in the reverse direction it maps to
ꠀꠋ, which reads back AZ — a documented asymmetry.

### 4.6 Conventional MIS spellings vs Nagri phonetics
Two divergences between Nagri phonetics and Mahbubul Alom's established
MIS spellings: Dhaka (Nagri ꠓꠣꠇꠣ [ɖáxa] → DAXA by rule; his spelling
WAKA, seeded as exception) and Bangladesh (Nagri ꠛꠣꠋꠟꠣꠖꠦꠡ
[baŋlaɖeʃ] → BAZLAWEY by rule; his spelling BANGLAWES). BANGLAWES needs
a suffix family (BANGLAWESOR, BANGLAWESO, …) to apply consistently in
running text; it is listed here as a proposed exception family pending
his confirmation, so pilot output keeps the rule form BAZLAWEY*.
Similarly ꠐꠦꠈꠣ "taka" converts to TEXA (Nagri TTO=/ʈ/) while his
corpus writes VAKA — **decided by Mahbubul Alom on 19 December 2026: TEXA** is the converter form.

### 4.7 Exception-list mechanics
`EXCEPTIONS` in the converter is a word→spelling map, the same mechanism
MediaWiki's Language Converter provides (word-level conversion rules,
plus `-{...}-` manual markup in article text for one-off overrides).
Seeded entries: ROXVO, ICCA, SANCOQA, BEZK, SILETI, SILET, WAKA. The
list is expected to grow from flagged-word review; each entry should
carry its justification (r12a transcription or established MIS spelling).

---

## 5. Verification against the v1 table

The earlier v1 document (`../nagri-mis-conversion-table.md`, with its own
script) was checked claim by claim against r12a and the Unicode chart:

- **Tone merger (10 high-tone letters): confirmed.** KHO, GHO, CHO, JHO,
  TTHO, DDHO, THO, DHO, PHO, BHO are the high-tone series in r12a.
- **K/X context rule: confirmed** (r12a: "[k] before or after i or u, or
  when geminated"). Both scripts implement it; outputs agree on all
  test words.
- **J for /z~dʒ/: confirmed** (r12a JO "z~d͡ʒ").
- **S for চ: confirmed as the right default** (r12a CO "s~t͡ʃ", native
  value /s/; matches Mahbubul Alom's corpus). C remains his open choice.
- **SILETI exception: confirmed.** ꠍꠤꠟꠐꠤ is [sileʈi] with lexical /e/,
  and SILETI/SILET are his established spellings. Adopted.
- **Errors in v1 corrected here:**
  - v1 kept every medial inherent vowel, giving NAGORI, IKOTA, WINOTA,
    MOIMONOYIZ. r12a transcriptions (naɡɾi, etc.) and Sylheti phonetics
    require deletion: NAGRI, IKTA, WINTA, MOIMONYIZ (§2.2).
  - v1 gave ROXV for ꠞꠇ꠆ꠔ "blood"; r12a transcribes ɾɔxt̪ɔ — final
    inherent is pronounced: ROXVO (exception).
  - v1 had no exception for ꠛꠦꠘꠇ "bank" (BENOX) or ꠌꠣꠘꠌꠠꠣ
    (SANOSOQA); corrected to BEZK and SANCOQA.
  - v1 passed Nagri poetry marks through as raw Nagri characters in MIS
    output; they now map to "," and are counted in coverage.
  - v1 reported tone-loss words but had no coverage/unknown-character
    reporting; the reference converter reports all three.
- v1's bidirectional design and its UDHR-sentence result
  (HOXOL MANUY YAWINOBABE HOMAN IJJOV AR HOX LOIA FOEWA OE) are reproduced
  exactly by the reference converter.

The v1 files are left intact; `nagri-to-mis/nagri_to_mis.py` supersedes
the v1 script.

---

## 6. Pilot results

Three real articles (title + first paragraph(s)), fetched from
syl.wikipedia.org on 19 December 2026. Full side-by-side texts, flags,
and tone lists are in `pilots/`.

| Pilot | Nagri chars | Converted by rule | Passthrough | Unknown | Words | Tone-loss tokens | Flagged words | Exceptions used |
|---|---|---|---|---|---|---|---|---|
| ꠐꠦꠈꠣ → TEXA (Taka) | 265 | 262 (98.87%) | 3 poetry marks | 0 | 61 | 20 | 1 | BEZK |
| ꠝꠂꠝꠘꠡꠤꠋ ꠎꠤꠟꠣ → MOIMONYIZ JILA | 377 | 377 (100%) | 0 | 0 | 65 | 11 | 7 | — |
| ꠎꠤꠔꠞ ꠖꠤꠘ → JIVOR WIN (Victory Day) | 395 | 393 (99.49%) | 2 poetry marks | 0 | 82 | 25 | 7 | — |
| **Total** | **1,037** | **1,032 (99.52%)** | **5** | **0** | **208** | **56 (26.9%)** | **15** | **1** |

Titles convert cleanly: TEXA; MOIMONYIZ JILA; JIVOR WIN. Sample
sentences read as fluent MIS, e.g. pilot 3: "JIVOR WIN , BIJOE WIBOY ,
BAZLAWEYO BIYEY WIN HIYABE RAYTIOBABE WEYOR HOXOLOXANO FALON XORA OE ."
and pilot 2: "MOIMONYIZ JILA BAZLAWEYOR ATONOMBOR BIBAGIO YOHOR AR
HOXOLOVONE HURU SITI XORFOREYON ."

Readability notes:

- Every Nagri character in 1,037 chars of real article text is covered
  by a rule or the poetry-mark mapping; zero unknowns. The script
  inventory of sylwiki prose is fully inside the table.
- The deletion rule (§2.2) is doing real work: without it, pilot 2/3
  produce IKOTA, WINOTA, MOIMONOYIZ, SINONIV; with it, IKTA, WINTA,
  MOIMONYIZ, SINNIV — the forms a Sylheti reader expects.
- 15 words (7.2% of tokens, unique-word basis per pilot) are flagged for
  inherent-vowel review; each is a genuine lexical judgement (e.g.
  YAWINOVAR kept vs possible deletion; WINKU deleted vs possible
  retention). This is the expected exception-list workload, comparable
  to other converters' manual-rule maintenance.
- Tone loss is the dominant fidelity limit: 26.9% of tokens. It does
  not block readability (tone is predictable from context for fluent
  readers, as in other tone-merging Latin orthographies), but it must be
  disclosed to the community.
- sylwiki orthography quirks surface faithfully: anusvara spelling
  (BAZLAWEY), OO-sign locatives (BAZLAWEYO), the ৳ sign and Latin "BDT"
  pass through, poetry mark ꠪ used as a separator becomes ",".

---

## 7. Mapping to a Wikimedia Language Converter implementation

MediaWiki's Language Converter renders one wiki's content in multiple
script variants from a single source text. Precedents: Serbian
(sr-ec/sr-el), Balinese (ban-bali/ban-latn), Tachelhit (shi-tfng/
shi-latn), Inuktitut. The Wikimedia Language Committee already raised a
converter for Sylheti in October 2024 (Nagri readability concern), so
this proposal aligns with an existing LangCom suggestion.

### 7.1 Variants

- `syl-sylo` — Sylheti in Syloti Nagri (existing content; default)
- `syl-latn` — Sylheti in MIS Latin (converted view; falls back to
  `syl-sylo`)
- Readers pick a variant in preferences / variant tabs; editors keep
  writing Nagri. Article titles convert by the same tables, with
  `-{...}-` manual markup available for title exceptions.

### 7.2 What the implementation needs (Phabricator task contents)

1. **Variant registration:** add `syl-sylo` and `syl-latn` variant names
   (LanguageNames / Names data) and declare them in the Sylheti language
   class (`LanguageSyl.php`: `getVariants()`, `getVariantFallbacks()`
   with syl-latn → syl-sylo fallback).
2. **Converter tables:** a `SylConversion` table file (following the
   `ZhConversion`/`SrConversion` pattern) with:
   - bidirectional character/syllable rules from §1–§2 (consonant+vowel-
     sign units, dvisvara, anusvara, digits, punctuation);
   - the K/X context rule and the §2.2 deletion rule expressed as
     generated local replacement patterns (contexts are at most
     vowel + C1 + C2 + vowel-sign, so they enumerate to a few hundred
     table entries — no custom code needed);
   - word-level exception rules seeded from §4.7 (SILETI, WAKA, BEZK,
     ICCA, SANCOQA, ROXVO, …), maintainable by the community;
   - tone merger documented in the table header (high-tone letters map
     to the same Latin letter; reverse direction emits low-tone letters).
3. **Tests:** LanguageConverter test cases ported from the 53 unit tests
   and 9 round-trips here, plus parser tests with the three pilot
   paragraphs as fixtures.
4. **Community consensus:** link to the sylwiki community discussion
   approving the variant and the MIS spelling choices (S-vs-C, tone
   handling, BANGLAWES/TEXA conventions) — LangCom requires local
   consensus for converter deployment.
5. **Interface messages (optional, later):** translatewiki can host
   `syl-latn` interface translations once the variant exists; not a
   blocker for content conversion.

### 7.3 What this evidence shows for the proposal

- Conversion is mechanical and near-total: 99.5% of characters in real
  articles convert by rule, 0 unknowns, with a small, well-understood
  exception workload (15 flagged words / 208 tokens) and one disclosed
  fidelity limit (tone, 26.9% of tokens).
- The reverse direction works well enough for round-trip title tests,
  which matters if editors later write in Latin and convert back.
- The remaining decisions are community/orthography decisions, not
  technical blockers: S vs C for চ, tone marking, and conventional
  spellings (BANGLAWES, TEXA/VAKA).

---

## 8. Reproduction

```sh
cd files/nagri-to-mis
python3 nagri_to_mis.py --test                      # 53 + 9 tests
python3 nagri_to_mis.py "ꠍꠤꠟꠐꠤ ꠘꠣꠉꠞꠤ" --report
python3 nagri_to_mis.py --reverse "SILETI NAGRI"
python3 run_pilots.py                                # regenerates pilots/
```

## Sources

- r12a, Syloti Nagri character database: <https://r12a.github.io/scripts/sylo/syl-characters.html>
- Unicode code chart, Syloti Nagri U+A800–U+A82F
- Mahbubul Alom, *Sylheti Spelling and Pronunciation Rules* (MIS/MSS),
  `~/workspace/user/files/Sylheti_Transliteration__2.pdf`
- Sylheti Wikipedia articles (CC BY-SA 4.0): ꠐꠦꠈꠣ, ꠝꠂꠝꠘꠡꠤꠋ ꠎꠤꠟꠣ,
  ꠎꠤꠔꠞ ꠖꠤꠘ — URLs in `pilots/`
- v1 table: `../nagri-mis-conversion-table.md` (verified in §5)
