# Changelog

All notable changes to the dataset. Format follows Keep a Changelog; versions
follow SemVer (major = schema break, minor = new records, patch = corrections).

## [Unreleased]

- Link seven catalog records to their matching GBC Photonics product pages.
- Add external references, an evidence review workflow, and a first Cisco
  Catalyst 9500 lab candidate. Add date and port fields to the community form.
- Bring the README counts and citation metadata up to the v0.61.0 baseline.

## [0.61.0] - 2026-09-18

### Added
- **Coding register for `Q28SSLBLWE080CGP`**, the B side of the BiDi ZR4 pair: 3 rows from the product page list read 2026-09-18. Replaces the empty `none-supplied` register published in 0.60.0 one release earlier.
- No new module. This release closes the gap 0.60.0 opened and answers the question it left open.

### The two halves are coded alike — checked, not assumed
- The B-side list names the same three vendors in the same way as the A-side: Cisco and Huawei as generic 100G QSFP28 ports, and a native GBC row carrying **its own** part number, with the side letter and position 10 both right.
- **That is not a rule and it was worth checking.** The 40 km BiDi pair in this dataset carries **different** Juniper part numbers on its two halves — `740-173676` against `740-173677`, consecutive catalogue numbers with opposite suffixes. Symmetric coding is what one hopes for and not what always happens.
- Release 0.60.0 refused to read the A-side list across to the B side and said a buyer needs coding confirmed for both halves. The caution was right; the reading it warned against happens to have been correct here. Both records now carry the verified statement.

### Both pages carry the Singlemode / Multimode error
- 0.60.0 recorded "Medium transmisyjne: **Singlemode / Multimode**" on the A-side page as the most consequential page error in this dataset — an 80 km single-mode module offered as multimode-capable.
- **The B-side page carries it too.** Two pages with the same error is not a typo; it is a property of how this pair's pages are built, which is the more serious reading and a clearer thing to take to whoever maintains them.

### The sibling pages are not built consistently
- The A-side page files the module under "Moduły 100/400/800G", the B-side under "Moduły optyczne".
- The A-side transmission-method row says "**4x** LAN-WDM"; the B-side says only "Lan-WDM", so one states the lane count and the other does not.
- Neither has an operating temperature row. Prices are identical, 2387.00 USD net on both.

### Document accounting
- `Q28SSLBLWE080CGP` now cites the copy hosted under its own product page (identifiers `14316/33464`) rather than the A side's (`14315/33463`). Same document, hosted twice — the O-band family precedent, where each channel record cites the copy linked from its own page.
- Each copy was supplied twice, as a base file and a `-2` duplicate, so **four files for one document**.

## [0.60.0] - 2026-09-18

### Added
- **Two new modules, a matched pair**: `Q28SSLALWE080CGP` (Side A) and `Q28SSLBLWE080CGP` (Side B) — QSFP28 100G-ZR4 **BiDi**, four LAN-WDM wavelengths each way on **one fibre**, eight in all, EML + PIN with an SOA, 80 km, simplex LC. Forty-fifth and forty-sixth modules, and the first pair here whose datasheet covers both halves in one document.
- A-side register: 3 rows. **B-side register: empty, `none-supplied`** — no B-side page was supplied, and the A-side list is not read across.

### First use of the `AL`/`BL` side codes, and a reach that is not the reach
- The bandwidth field carries four BiDi side codes. The four existing BiDi pairs here all use `AB`/`BB`, single-lambda, one wavelength each way. **These are the first to use `AL`/`BL`, the 4WDM BiDi codes.**
- **The legend spells that entry "4WDM-20 BiDi A-Side" and these are 80 km parts.** The `-20` belongs to the legend text, not to what the code asserts: the distance field reads `080` and governs. `AL`/`BL` say four wavelengths and which half of the pair, and nothing trustworthy about distance — a code used for part of its printed meaning, like the `L` power class on the single-rate ZR4 pair.

### One fibre instead of two, for 2 dB and a matched pair
- Four 80 km modules now sit in this dataset. Three are duplex ZR4 — two fibres, four wavelengths one way on each — with a **30.0 dB** budget. This pair puts all eight wavelengths on **one** fibre for **28.0 dB**.
- **That is the trade**: half the fibre on an 80 km span, which is usually the expensive part, against about 2 dB of margin and the need to order, stock and install two different part numbers the right way round.

### Which side transmits on which group is inferred, not stated
- One pair of optical tables covers both part numbers and lists **both** wavelength groups in each, transmit low-then-high and receive high-then-low. This record reads that row order as Side A transmitting 1273–1287 nm; **nothing on the document says so.**
- The consequence is limited and is stated as such: the pairing rule is unaffected either way, and the halves mirror whichever assignment is right. It matters only for direction-dependent planning — an OADM, a directional filter, a one-way amplifier. Recorded as `bidi.side_assignment_note`.

### The product page offers an 80 km single-mode module as multimode
- "Medium transmisyjne: **Singlemode / Multimode**". It is single-mode only, with four wavelengths between 1273 and 1309 nm where multimode fibre is neither graded nor specified. **A buyer reading that row and putting this on an OM3 or OM4 plant gets no link and no obvious reason why.** Every other page in this dataset states one medium. This is the most consequential page error recorded here so far.
- The page's "Simplex" row, by contrast, is **correct** — worth saying, because the same row is wrong on seven other pages here.

### The sensitivity is measured with a better transmitter than the spec allows
- Note 1 measures the -26 dBm sensitivity at **ER = 8.2 dB**. The transmitter table's own extinction ratio minimum is **6.0 dB**. A compliant transmitter at 6.0 dB will not deliver the same sensitivity, so the figure is an upper bound and not a worst-case pairing. The 28.0 dB budget inherits the caveat and says so.

### No damage threshold anywhere on the document
- Not in the absolute maximum table, not in the optical table. Every other 80 km module here states one. Maximum launch is +6.0 dBm per lane and the receiver's specified ceiling is its **overload** at -7 dBm — an overload is not a damage limit. **A direct connection applies 13 dB more than the receiver is specified to accept and the datasheet does not say whether it survives.** Attenuate by at least 13 dB and treat the part as at least as hazardous as the duplex ZR4s, which publish +6.5 dBm.

### Seven further datasheet defects
- The feature list claims "**Supports 100GBASE-ER1-80 BIDI**". ER1 is single-wavelength; this module carries four wavelengths per direction, as its own table shows. The two cannot both describe this part.
- The upper group's L3 window is printed `1308.09 / 1309.14 / **1310.09**` nm — **the only asymmetric window on the sheet**, 1.05 nm below the centre and 0.95 above where every other lane is symmetric to within 0.01 nm. The symmetric and standard value is 1310.19 nm, which the ER8 sheet here prints. Recorded as printed with the correction named.
- The lower group's L0 typical is printed **1273.55** nm against the standard grid's and the ER8 sheet's **1273.54**.
- CAUI-4 is cited as "IEEE **802.3cbm**". No such amendment exists; CAUI-4 is in 802.3bm.
- The absolute maximum table gives a humidity maximum and **no minimum**.
- **The pin table contradicts the pin diagram on the same page**: pin 37 is `Tx3n` in the table and `Tx1n` in the diagram, and `Tx3n` already appears at pin 34 — so the table names one signal twice and never names Tx1n. Four transmitter pins are also described as "Data output".
- The 103.125 Gbps rate is stated twice in two consecutive feature bullets.

### Confirmations
- **This sheet states the input impedance and the termination mismatch as two separate rows with correct units** — 100 ohms typical, 10 % maximum. Clearest instance in the dataset, and a third confirmation of the reading applied to `Q28SSLOLQD010CGP` and `Q28DSLOLQE025CGP`.
- Supply current 1585 mA at 3.465 V is 5.49 W against a stated 5.5 W maximum. Third GBC sheet whose current and power agree at the limits.
- The only GBC sheet here to cite **EU Directive 2015/863/EU** by number rather than a RoHS generation.
- The datasheet was supplied twice, as the base file and a `-2` copy; the two are the same document.

## [0.59.0] - 2026-09-18

### Added
- **New module `Q28DML85DV010CGP`** — QSFP28 dual-rate 100GBASE-SR-BiDi / 40GBASE-SR-BiDi, two wavelengths (850 and 910 nm) bidirectional over a **duplex** multimode pair, 26.5625 GBaud PAM4, LC duplex, 100 m OM4. Forty-fourth module.
- Its register: 1 row — Cisco `QSFP-40/100-SRBD`. New OEM class `100gbase-sr-bidi-qsfp28`.

### The part number uses a code its own datasheet's legend does not define
- Position 9 reads **`D`**. The transmission-method legend printed on **page 9 of this very document** lists `S`, `Q`, `C`, `T` and `W` — and `W` is the BiDi code, which the single-mode BiDi parts in this dataset use correctly. This module is BiDi and uses `D`.
- Second position-9 finding after the SR8's `Q` on an eight-lane module, and the first where the character is **absent from the legend entirely** rather than wrong for the module.

### It will not start below +10 °C, and its part number says commercial
- Position 14 reads `C`, Commercial, which on every other module here means 0 to 70 °C. This one gives **+10 to +60 °C at 100G** and +10 to +70 °C at 40G.
- **A cold start in an unheated cabinet or a cold aisle in winter is outside specification.** No other commercial-coded module in this dataset has that constraint.
- And **running it at 100G costs 10 °C of thermal headroom** against running the same module at 40G — 60 °C against 70 °C. A chassis marginal on cooling may hold 40G and not 100G.
- **The product page has no operating temperature row at all**, where every other module page here prints one. Of all the pages to omit it, this is the module where it matters.

### The datasheet contradicts itself on where the FEC lives
- The feature list says "**Onboard** forward error correction". Note 1 says "FEC provided by **host** system", note 2 says "FEC required on **host** system to support maximum distance", and the operating conditions table publishes a **pre-FEC** BER of 2.4E-4 with a post-FEC 1E-12.
- Three of four point at the host, and a module with integrated FEC specifies its receiver against a post-FEC figure — which is exactly how the O-band xWDM family here, whose FEC really is onboard, presents itself. Recorded as **host FEC** with the feature line flagged. **A buyer must not read "onboard FEC" as meaning the host needs no FEC configuration.**

### The product page understates the fibre count — the opposite of its usual error
- It says "Typ transmisji: **Simplex**" for a module that uses an ordinary **two-fibre duplex LC** cord. Six parallel modules in this dataset carry "Duplex" where they need eight, twelve or sixteen fibres; this is the first page to err the other way. Simplex would be right for the single-mode BiDi parts here, which do put both directions on one fibre. **A buyer ordering simplex patch cords cannot connect this module.**
- The page also omits the modulation row, which it carries on every other module page.

### OM5 earns its keep here
- 150 m at 100G against OM4's 100 m. OM5 is the wideband grade for 850–953 nm and this module uses 850 and 910 nm — precisely the case it exists for. Contrast the SR8 record, which notes OM5 buys a single-wavelength parallel module nothing.

### Firsts on the document
- **The only DMI accuracy table in this dataset**: temperature ±3 °C, supply ±0.15 V, RX and TX power ±2 dB, bias ±10 %, with a footnote adding ±1 dB of multimode measurement variation for **±3 dB total**. Use the ±3 dB figure when setting alarm thresholds.
- The only GBC datasheet here that prints a **full 38-pin pad layout**.
- The only one whose **copyright (2025) is newer than its revision** (v.220608.01F, 2022) — and the only one not stamped 2020.
- The only one with **no RoHS statement anywhere**.
- Its `Zin`/`Zout` rows are correctly in **ohms**, which together with the dual-rate ZR4's correctly-named termination mismatch shows GBC stating both quantities properly elsewhere while two sheets conflate them.

### Smaller findings
- The receiver sensitivity formula is printed **`Max (-6.6, SEQC - 8)`** — SEQC for SECQ, and the symbol is spelled correctly nowhere on the page.
- Note 1 refers to **mTDEC** where the table gives **TDECQ**.
- **The 40G mode has no optical table at all** — only reaches and a temperature range. No 40G budget is derived, and a 40G link should be planned on the far end's specification.
- Only the clean-transmitter budget is published, **2.4 dB**; the worst-case subtraction goes negative and is not a budget, for the same reason as on the SR8 — the OMA-minus-TDP floor caps a minimum-OMA transmitter's eye closure at 1.4 dB.
- Supply current is derived at **nominal** voltage here (1.21 A × 3.3 V = 3.99 W) where the ER8 and dual-rate ZR4 derive theirs at **maximum** voltage. Different conventions, neither wrong.
- Sixth GBC datasheet that does not contradict itself on the damage threshold.

## [0.58.0] - 2026-09-18

### Added
- **New module `Q28DSLOLQE080CGP`** — QSFP28 100G-ZR4 **dual rate 100GbE / OTU4 4I1-9D1F**, four LAN-WDM lanes, LC duplex, 80 km, EML + PIN with an SOA. Forty-third module.
- Its register: **1 row** — Nokia `1AB474800044`, the narrowest published list here that names a part number at all.

### Three ZR4 modules now make a matrix, and neither field describes the optics
- Position 4 carries the rate (`S` single, `D` dual) and position 10 the power class (`E` 5.5 W, `L` 4.5 W). Three of the four cells are filled; a dual-rate low-power part would read `Q28DSLOLQL080CGP` and none is held here.
- **All three give the same 30.0 dB budget from identical optical figures.** Position 4 buys OTU4 framing, position 10 buys a watt. On the published prices the rate field costs about half again as much: 1227.20 USD single rate against 1848.00 USD dual.
- A reader who decodes these part numbers expecting the letters to say something about the light finds nothing — and a reader who ignores them orders the wrong product. Recorded as a table in the reference file.

### Their three published lists share nothing
- This module names **Nokia alone**. `Q28SSLOLQE080CGP` names seven vendors and no Nokia part number. `Q28SSLOLQL080CGP` names two rows and no host part number at all.
- **Not one host part number is shared between the three**, for three modules whose optics are specified identically. Recorded on the register and in the OEM class, which now states that `gbc_modules` holds only the single-rate 5.5 W part because coding is evidenced for that one alone.

### One optical table for both framings, unlike the other dual-rate part
- This sheet gives **one** optical table listing both signalling rates in the same rows. The dual-rate eLR4 `Q28DSLOLQE025CGP` gives **two**, and they disagree — 4 dB extinction ratio in Ethernet against 7 dB in OTU4.
- Here one extinction ratio minimum of 6 dB covers both. **This document asserts the optics are identical in the two framings and the eLR4's does not**, which is the more useful statement: a budget computed once holds in both modes.

### It settles an inference carried on two other records
- `Q28SSLOLQD010CGP` and `Q28DSLOLQE025CGP` both label an electrical row "Input Impedance (Differential)" and give it a maximum of **10 %**. Those records say an impedance is not a percentage and infer the quantity is the **differential termination resistance mismatch**.
- **This sheet prints it under that exact name**, at the same 10 %, on both transmitter and receiver sides. The inference no longer rests on reasoning — a GBC document states it. Both records updated.

### And it states the FEC basis its single-rate sibling only asserted
- A footnote reads "Sensitivity is specified at **BER@5E-5 with FEC**" — a pre-FEC reference and a specified measurement condition. `Q28SSLOLQE080CGP` claims host FEC in one applications line and gives no BER at all. Same conclusion, better evidence.

### The best of the three ZR4 sheets
- It carries the eye mask margin, the receive OMA row and the 31 GHz electrical cutoff the single-rate sheet omits, names **G.652** in its link distance row, puts the damage threshold in its absolute maximum table where the single-rate sheet has no such row, and its supply current of 1.5873 A at 3.465 V is **5.50 W** — matching the stated maximum exactly. Second GBC sheet here where current and power agree at the limits.
- Fifth GBC datasheet that does not contradict itself on the damage threshold.

### Still carried over
- Transmit wavelength rows leave the typical column empty, so **neither ZR4 sheet ever states the four nominals**.
- The receiver table labels its wavelength rows "**Transmit** wavelengths".
- Inter-lane launch power difference printed in **dBm** where a ratio belongs in dB.
- No digital diagnostics in the feature list — the two ZR4 sheets are the only GBC QSFP28 documents here that omit it. `ddm` recorded true on the MSA claim alone.
- Relative humidity minimum **5 %** against the single-rate sheet's 15 % — the one absolute-maximum figure the two disagree on.
- "RoHS 2" — a fifth different RoHS phrasing across GBC sheets.
- Sixth NRZ instance of 0.57 UI and 228 mV with no PAM4 annotation.

### Two of these will destroy each other on a patch cord
- +6.5 dBm launch against a +6.5 dBm damage threshold, **no margin**, and 13.5 dB of attenuation needed to stay inside the -7 dBm maximum receive power. Identical to both single-rate siblings; all three are long-haul transmitters.

## [0.57.0] - 2026-09-18

### Added
- **New module `Q28SSLOLQE080CGP`** — QSFP28 100G-ZR4, four LAN-WDM lanes, LC duplex, **80 km**, EML + PIN with an SOA, host FEC. Forty-second module.
- Its register: 7 rows, four with real OEM part numbers. New OEM class `100g-zr4-qsfp28`.

### This corrects a reading this dataset has carried since the reference file was written
- `reference/gbc-part-number-scheme.md` has said that `Q28SSLOLQL080CGP` carries `L` — DFB/DML in the legend — while its description says EML, and counted that as **one of two proven instances where position 10 cannot be trusted**.
- **That was the wrong diagnosis.** This module is a second, real, orderable ZR4 at 80 km with the same four LAN-WDM lanes, the same 8.0–12.5 dBm total launch, the same 6 dB extinction ratio, the same -28 dBm sensitivity, the same damage threshold and eye mask, and **the same 30.0 dB budget**. What differs is **5.5 W against 4.5 W**. The pair is a power pair: GBC uses `L` for the low-power half of its legend meaning and disregards the DFB/DML half, on a family the legend has no code for — an EML at low power. The field is not written wrongly; it is written with half its meaning.
- **One genuine laser-field mismatch remains** in this dataset, `QDDSSL75TEDSHCGP`, whose `E` claims an EML for a coherent transmitter that cannot be one. Corrected on the reference file and on the `L` variant's record.

### And it makes a known page defect considerably worse
- The `Q28SSLOLQL080CGP` product page prints its part number twice, differing at position 10: `...QL080...` in the product code field and `...QE080...` in the key features line. This dataset read that as hesitation over an ambiguous code.
- **The key features line names a different real product** — the 5.5 W part. A typo produces a string nobody sells and order entry catches it. Naming the wrong sibling produces a **valid order for the wrong module**, and nothing catches it until a line card's power budget does. **Order against the product code field.**
- The same may be true of a second page. `Q28SSLOLQE040CGP` is printed as `...QD040...` in the GBC row of its own compatibility list. That was read as a second typo; it should now be re-checked, because **if a `Q28SSLOLQD040CGP` exists, that page is naming a sibling too.** No datasheet for such a part is held here.
- The reference file now separates the three distinct risks position 10 carries: half-meaning, plain error, and being the only thing dividing two real products.

### Two 80 km modules, and they are not alternatives
- This one carries its own SOA, has 30.0 dB of budget and drives 80 km unaided. `Q28SSL0XXE080CGP` is one C-band DWDM carrier with 6.0 dB and no amplifier, for an amplified and dispersion-compensated line. Same number in the title, different engineering.
- **This part's numbers do support its title**, unlike that one's. At the 0.32–0.40 dB/km G.652 shows at 1310 nm, 80 km is 26–32 dB against a 30.0 dB budget — tight at the worse end, which is what an 80 km part with an SOA should look like. And at 1310 nm chromatic dispersion on G.652 is near zero, which is why an O-band ZR4 needs no compensation where a C-band part does.

### Two of these will destroy each other on a patch cord
- Maximum average launch is **+6.5 dBm per lane** and the receiver damage threshold is **+6.5 dBm per lane** — exactly equal, **no margin at all**. The specified maximum average receive power is -7 dBm, 13.5 dB below the maximum launch, so a short link needs **at least 13.5 dB** of attenuation to stay in specification.

### Every coded part number is a 40 km part
- All four named host part numbers are ER4 or ER4L — Cisco `QSFP-100G-ER4L-S`, Edgecore `ET7402-ER4`, Juniper `740-071175 (QSFP-100G-ER4L)` — which is the 40 km class, against this module's 80 km. **ZR4 appears to have no OEM part number of its own.** The optics are unaffected, but a host inventories the module as a 40 km part and reach-based tooling will under-report the link by half. Recorded on every row and in the new class file, with `relation=variant` throughout.

### Datasheet defects
- **The running header has been injected into two table rows.** The supply voltage row reads "Supply Voltage VCC **Transceivers** 0 3.6 V" and the lane 1 transmit wavelength row reads "λC1 1299.02 -**Transceivers** 1301.09 nm". Figures either side are intact and recorded; the layout is not.
- The receiver optical table labels its wavelength rows **"Transmit wavelengths"**.
- The transmit wavelength rows leave the typical column empty, so **this sheet never states the four nominals** that every other LAN-WDM sheet here prints.
- The feature list mentions no digital diagnostics, which every other GBC QSFP28 sheet does. `ddm` is recorded true on the MSA claim alone — weaker evidence than elsewhere.
- Inter-lane launch power difference printed in **dBm**; a difference between two powers belongs in dB.
- Relative humidity minimum **15 %**, the highest floor of any GBC sheet here.
- Fifth NRZ instance of 0.57 UI and 228 mV with no PAM4 annotation, here with the symbols EW15/EH15. Confirms 0.55.0 again.

## [0.56.0] - 2026-09-18

### Added
- **New module `Q28DSLOLQE025CGP`** — QSFP28 dual-rate 100GBASE-eLR4 / OTU4 4I1-9D1F, four LAN-WDM lanes, LC duplex, **25 km**, EML + PIN. Forty-first module.
- Its register: 2 rows, both `untested`, no native GBC row.

### The OTU4 table does not reach the 25 km the part is sold as
- This part differs from `Q28DSLOLQE010CGP` in the distance field alone. **The Ethernet table moves as a longer reach should** — OMA budget 7.3 → **11.2 dB**, stressed 5.5 → **8.7 dB**.
- **The OTU4 table does not move at all.** Every figure in it matches the 10 km sibling's OTU4 high-extinction-ratio case exactly: the same -2.5 to 4.5 dBm launch window, the same -10.3 dBm sensitivity, the same 5 and 5.5 dB channel power differences, the same 1.5 dB optical path penalty. Same **7.8 dB** budget at 10 km and at 25 km.
- Work the arithmetic with the 0.32–0.40 dB/km that G.652 shows at 1310 nm — a textbook range, labelled as such in the record and not a datasheet figure. **7.8 dB covers roughly 20–24 km of bare fibre**, and the table's own 1.5 dB optical path penalty leaves **6.3 dB, or roughly 16–20 km**. The Ethernet mode's stressed 8.7 dB covers roughly 25–27 km, which is the design point for a 25 km part.
- **So in Ethernet framing this module reaches what it claims and in OTU4 framing the published numbers do not get there.** Two readings are possible and the datasheet does not distinguish them: the OTU4 table was carried over unchanged, or the OTU4 mode genuinely reaches less. Recorded as `derived.otu4_reach_problem`, as an open question rather than a specification. **A 25 km OTU4 link should not be quoted from this document.**
- Nothing is changed on the 10 km record as a result: at 10 km those same figures are comfortable.

### Two modules called eLR4 at two different reaches
- `Q28SSLOLQE020CGP` is eLR4 at 20 km and this is eLR4 at 25 km. **The name carries no fixed distance** — it is the industry term for the parts between IEEE's LR4 at 10 km and ER4 at 40 km, and IEEE specifies neither.
- **They reach their distances by opposite means.** The 20 km part launches harder (OMA minimum +1.0 against -1.3 dBm, 2.3 dB more); the 25 km part hears deeper (stressed sensitivity -10.0 against -6.8 dBm, 3.2 dB more). Net stressed budgets 7.8 dB at 20 km and 8.7 dB at 25 km. A buyer constrained on launch power at the near end and one constrained on loss at the far end want different modules, and the reach figure alone does not say which.

### One transmitter, two extinction ratios
- The OTU4 table demands **ER ≥ 7 dB** where the Ethernet table demands **≥ 4 dB**. The same transmitter has to hold a 3 dB tighter extinction ratio to be compliant in OTN framing — the one parameter where the two modes make materially different demands.
- The OTU4 table also states **no OMA row at all**, so that mode can only be budgeted in average power, and **no stressed sensitivity**; it substitutes a 1.5 dB optical path penalty allowance.
- This sheet prints only the 7 dB extinction-ratio case where the 10 km sibling prints two cases per row separated by a vertical bar.

### A fourth NRZ instance confirms 0.55.0
- 0.57 UI and 228 mV appear again on an NRZ module with no PAM4 annotation — fourth instance after SR4, SWDM4 and the LR4 DML sheet, against four QSFP-DD PAM4 sheets giving 0.265 UI and 70 mV under the annotation. The reading settled in 0.55.0 holds.

### Smaller findings
- The absolute maximum table contains a row labelled **"Operating Relative Humidity"**. An operating range does not belong in an absolute maximum table; the LR4 DML sheet puts the same figures under a plain heading in the same table. Recorded as an operating range on the strength of the label.
- Transmitter eye width and eye height are printed in the **Typical** column here and in the **Minimum** column on the LR4 DML sheet, with the same values. One placement is wrong; recorded as printed on each.
- Same Zin/Zout "10 %" mislabel as the LR4 DML sheet — the quantity is the differential termination mismatch.
- The Ethernet table states **no SMSR**; the OTU4 table does, at 30 dB. A transmitter does not change its side-mode suppression with the framing, so that is an omission rather than a difference.
- No damage threshold in the absolute maximum table, where the LR4 DML sheet has one; the figure appears only inside the two optical tables.
- The Juniper coding is **`JNP-QSFP-100G-LR4`, a 10 km part number, on a 25 km module.** The optics are unaffected, but a host will inventory this as a 10 km LR4 and reach-based tooling that reads the part number will under-report the link. Recorded on the register row.
- The page again gives "1310 nm" in its wavelength row and then lists all four LAN-WDM lanes correctly two rows below — second page in this dataset to do both.

## [0.55.0] - 2026-09-18

### Added
- **New module `Q28SSLOLQD010CGP`** — QSFP28 100GBASE-LR4, four LAN-WDM lanes at 25.78 Gb/s NRZ, LC duplex, 10 km, **DFB/DML transmitter**. Fortieth module.
- Its register: **19 rows**, the longest published list in this dataset and the only one that approaches a vendor register in size.

### One character apart, and the character is position 10
- `Q28SSLOLQD010CGP` and `Q28SSLOLQE010CGP` differ in **exactly one character** — `D` for DFB/DML against `E` for EML. Both are 100GBASE-LR4 at 10 km on the same four LAN-WDM lanes. **Two orderable products at two prices, and nothing else in the sixteen characters distinguishes them.**
- **Every optical figure the two datasheets share is identical**: total output 10.5 dBm, per-lane launch -4.3 to 4.5 dBm, OMA -1.3 to 4.5 dBm, OMA-minus-TDP -2.3 dBm, TDP 2.2 dB, SMSR 30 dB, the same six eye-mask coordinates, sensitivity -8.6 dBm, stressed sensitivity -6.8 dBm, damage threshold 5.5 dBm, VECP/J2/J9. **Both give 7.3 dB unstressed and 5.5 dB stressed.**
- **What the field buys is half a watt**: 3.5 W against 4.0 W. Plus half a decibel of extinction ratio given back (3.5 against 4.0 dB) and LOS thresholds 1 dB apart. On the published evidence the choice is power and price, not reach or margin.
- `reference/gbc-part-number-scheme.md` has warned since it was written not to trust position 10 without the datasheet, on two instances where the printed code contradicts the document. **The other half of the story is now recorded**: position 10 is also the field that decides which of two real products you receive. Those facts compound rather than cancel — reading it and believing it can give you the wrong module, and so can ignoring it. New section, with the rule that follows.

### An open question since 0.30.0 is resolved
- Releases 0.30.0, 0.49.0 and 0.54.0 recorded that the two QSFP28 single-lambda **PAM4** sheets annotate their receiver eye figures "@TP4, all 3 PAM4 eyes" while giving **0.57 UI and 228 mV**, and could not settle which half had been carried over.
- **This sheet gives the same 0.57 UI and 228 mV on an NRZ module with no PAM4 annotation at all**, joining SR4 and SWDM4 which do the same. Against that, all four QSFP-DD PAM4 sheets give 0.265 UI and 70 mV under the annotation.
- Direction settled: **0.57 UI and 228 mV are GBC's NRZ figures, and it is the values rather than the annotation that were carried onto the two PAM4 sheets.** The annotation is right for those modules; the numbers beneath it are not. Both records updated. The conclusion rests on the documents here, not on any statement from GBC, and the figures stay recorded as printed with the reading attached.

### The register and the published list disagree in both directions
- The EML sibling's **vendor register** carries nine vendors this page does not (Alcatel-Lucent, Aruba, Emerge, H3C, Intel, NVIDIA / Mellanox, Nokia, Palo Alto Networks, UfiSpace) and — the part that matters for a buyer — **two incompatible findings**, Ciena `XCVR-Q10V01` and H3C `JL275A`, which a published list has no way of expressing.
- This page carries three the register does not: a **Cisco ASR** part number, Huawei `02312KDM`, and PacketLight.
- The Cisco ASR row is recorded under the canonical vendor name `Cisco` with the platform distinction kept in the note: ASR-family routers are offered `QSFP28-100G-LR4` where the plain Cisco row offers `QSFP-100G-LR4-S`. That is a real coding distinction, not a duplicate.
- `100gbase-lr4-qsfp28` now states its gradings come from the EML register and apply to that part only. The new module is deliberately **not** added to its `gbc_modules`.

### The page gets the wavelengths right, once
- "Długość fali TX: 1310 nm" is wrong as usual — none of the four lanes is at 1310 nm. But **two rows below, the transmission-method row reads "Lan-WDM [1295.56, 1300.05, 1304.58, 1309.14 nm]", spelling out all four.** This is the only page in this dataset that states a full lane list, and it contradicts its own wavelength row. The ER8 page, for a module with eight lanes, states neither.
- "Duplex" is correct here — this genuinely is a two-fibre link.

### Smaller findings
- The electrical table labels two rows "Input/Output Impedance (Differential)" with symbols Zin and Zout and gives each a maximum of **10 %**. An impedance is not a percentage; the quantity is the differential termination **mismatch**, which the SR8 and ER8 sheets state correctly at the same 10 %.
- "Power dissipation < 3.5W" against a table maximum of 3.5 W — fourth GBC sheet with that mismatch.
- Optical return loss printed as a maximum of -26 dB where the EML sibling's record holds it as a minimum of 26 dB. Same figure, opposite convention on two sheets for the same interface.
- Revision `v.200903.01` — the **oldest** document in this dataset and the only one with no letter suffix. The EML sibling's is the newest, `v.221114.01H`, over two years later.
- Fourth GBC datasheet that does not contradict itself on the damage threshold.

## [0.54.0] - 2026-09-18

### Added
- **New module `QDDSSMOBQE010CGP`** — QSFP-DD 4x100G-LR1 breakout, four parallel 1311 nm lanes at 53.125 GBd PAM4, MPO-12, **10 km**. Thirty-ninth module.
- Its register: empty, typed `none-supplied` on the same reasoning as 0.51.0.

### Three reaches, one field, and the first clean proof of the claim
- `QDDSSMOBQE0-5CGP` (500 m), `QDDSSMOBQE002CGP` (2 km) and this part differ **only in the distance field**. All three now carry complete optical tables — **the first distance family here where that is true.**
- The numbers move monotonically with the field. Stressed OMA budgets: **1.1 dB → 2.3 dB → 4.8 dB**. Transmit OMAouter minimum: -0.8 → -0.2 → +0.7 dBm. Stressed sensitivity: -1.9 → -2.5 → -4.1 dBm. Optical return loss tolerance the other way: 21.4 → 17.1 → 15.6 dB, a longer-reach receiver being less tolerant of reflections.
- `reference/gbc-part-number-scheme.md` has claimed since it was written that the distance field is where a transmitter and a receiver get better rather than where a label changes. At 500 m QSFP28 and at 10 km LR8 that claim was untestable for want of numbers. **This family supplies them.**

### It pairs with the QSFP28 LR1, on thirteen matching figures
- Per lane, this module and `Q28SSLOBSE010CGP` agree on: the transmit OMAouter window (0.7–4.7 dBm), the average launch window (-1.4–4.5 dBm), **both** OMAouter-minus-TDECQ limits, the TDECQ ceiling, SMSR, extinction ratio, optical return loss tolerance, damage threshold, receive OMAouter maximum, average receive window, receiver reflectance and LOS hysteresis.
- The sensitivity floors agree too: the QSFP28 part states a flat **-6.1 dBm**, this one states **Max(-6.1, SECQ - 7.5)** — the same floor made conditional.
- Three things differ and none prevents a link: 1311 against 1310 nm nominal, both inside the shared window, and the two LOS thresholds. Recorded on both records.
- Two conditions, as for the 2 km pair: an **MPO-12 to four LC duplex harness**, and budget on this module's **stressed -4.1 dBm**, because the QSFP28 part publishes no stressed figure. And the commercial asymmetry again — the QSFP28 end is in the vendor register with graded rows, this end has no published list at all.

### The PAM4 eye figures: the QSFP28 pair is now the outlier
- Release 0.49.0 recorded that the two QSFP28 single-lambda sheets pair a "@TP4, all 3 PAM4 eyes" annotation with 0.57 UI and 228 mV, and could not settle which half was wrong.
- **All three QSFP-DD parallel O-band sheets give 0.265 UI and 70 mV under the same annotation** — the near-end 400GAUI-8 values the SR8 and ER8 sheets also give. So the QSFP-DD family is internally consistent and consistent with the electrical standard it cites, and the QSFP28 pair stands alone. Added to both QSFP28 records; still not resolved, but the doubt is now much better founded.

### The datasheet calls a breakout a 400GbE LR module
- The ordering row reads "QSFP-DD **LR** 1310nm 10km MPO SINGLE RATE **400GbE**". This is a **4x100G breakout**: four independent 100G-LR1 links on four fibre pairs, each terminating on a separate QSFP28 port. The Salumanus page title gets it right — "4xLR1 ... 4x100GbE" — and the datasheet does not. The 2 km sibling's ordering row has the same defect.
- A buyer reading the ordering row may expect one 400G link over four pairs, which is not what this does.

### Smaller findings
- **Sixth parallel module labelled "Duplex"** on its product page, after DR4, SR4, 4xFR1, PSM and SR8. The page also omits the **-12** from MPO-12.
- The page gives 1310 nm where the datasheet says 1311 — the QSFP28 LR1 sibling's figure, so the page appears to have taken it from the wrong document of the pair.
- Note 8 cites "IEEE Std **802.3cd** clause 140.1.1" for the stressed sensitivity BER. Clause 140 is where this family of PMDs lives and 802.3cd is the amendment that created it **for the 500 m variant**; the 10 km variant was added later. Right clause, wrong amendment for this reach. Recorded, not asserted — no copy held.
- Note 4 is attached to a transmitter reflectance row **that exists** here. On both QSFP28 single-lambda sheets the same note is orphaned.
- Third GBC datasheet that does not contradict itself on the damage threshold, after the SR8 and ER8.
- Operating humidity minimum **0 %**, as on the CWDM4 Ethernet Line sheet.

## [0.53.0] - 2026-09-18

### Added
- **New module `QDDSSLOLOE040CGP`** — QSFP-DD 400GBASE-ER8, eight LAN-WDM lanes, 26.5625 GBd PAM4, LC duplex, **40 km on G.652**. Thirty-eighth module, and the longest single-mode reach of any 400G part here.
- Its register: 4 rows, all `untested`, no native GBC row. Nokia and UfiSpace appear on no other published list in this dataset.

### It repairs the case for fixing the LR8 sheet
- This part differs from `QDDSSLOLOE010CGP` in **one character** — `040` against `010` — and its datasheet is dated **one day later**, `v.210401.01H` against `v.210331.01H`.
- Release 0.38.0 recorded the 10 km sheet's receiver table as unreadable and derived **no link budget** for it. This sheet, from the same template, carries a receiver table with the same parameter vocabulary and coherent values throughout.
- **One detail localises the fault.** The literal token `RS` with its defining note sits on the **Receiver sensitivity** row here and on the **Receive Power (OMAouter)** row on the 10 km sheet. So that table's labels and values are **displaced relative to one another**, not individually wrong.
- **No figure is carried across** — 10 km and 40 km do not share a receiver, and the LR8 record still derives no budget. What the LR8 record gains is a pointer: GBC Photonics has a coherent sheet of the same family, one day younger, to repair theirs against. That is a concrete thing to ask for.

### Three traces of copy-paste from the 10 km sheet
- The front page bullet reads "Single-Mode 8x53.125Gb/s **10km**" on a 40 km part, contradicting the description, the feature list and the operating conditions table, all three of which say 40 km.
- The IEEE claim reads "Compliant to IEEE 802.3bs 400GBASE-ER8". **802.3bs is the amendment the 10 km sibling cites, correctly, for LR8**, and it specifies the 2 km and 10 km eight-lane PMDs; a 40 km ER8 came later. No copy of either document is held here, so the claim is recorded rather than called false — but `ieee` is left **null** where the sibling's is filled, and it should not be quoted in this form.
- The revision date is one day after the sibling's.

### Two of these will destroy each other on a patch cord
- Maximum average launch is **+5.6 dBm per lane**; the receiver damage threshold is **-3.4 dBm per lane**. A direct connection applies **9.0 dB more than the receiver survives**. Even at the minimum launch of -0.6 dBm the margin is 2.8 dB the wrong way, and staying inside the specified -4.4 dBm maximum average receive power needs **at least 10.0 dB** of attenuation.
- This is a 40 km transmitter and it is not safe to loop back, bench-test or short-span without a fixed attenuator. Recorded as `derived.back_to_back_warning`.

### Budgets, and a sensitivity that is a formula again
- Sensitivity is `RS = max(-16.1, SECQ - 17.5)` dBm at 2E-4 BER before FEC. Unlike the SR8, **both branches are comfortably positive and both are published**: **18.5 dB** against a clean transmitter, **16.5 dB** at the 3.4 dB TDECQ ceiling.
- Lanes 5 to 8 sit at 1295.56, 1300.05, 1304.58 and 1309.14 nm — exactly the four LAN-WDM lanes the 100GBASE-LR4 modules use, and exactly the four O-band xWDM channels that fall on the grid.
- A limit no other module here states: the OMA received on any two lanes may not differ by more than **5.8 dB**. That constrains the demultiplexer and the wavelength-dependent fibre loss, not the module.

### Product page
- "Długość fali TX: 1310 nm" for a module whose eight lanes span **1273.54 to 1309.14 nm** and none of which is at 1310 nm. The transmission-method row repeats the same label, so **the page never says anywhere that this is a multiplexed module** — a buyer specifying filters or monitoring from it has no idea there are eight carriers across 36 nm.
- "Duplex" is, unusually, correct here: this genuinely is a two-fibre LC link, unlike the five parallel modules whose pages carry the label wrongly.

### Two firsts, on the good side
- Current and power agree at the limits: 4.444 A at 3.465 V is **15.40 W**, matching the stated maximum exactly. First GBC sheet here where they do.
- Damage threshold identical in both tables (-3.4 dBm). Second GBC sheet that does not contradict itself on that figure, after the SR8.

## [0.52.0] - 2026-09-18

### Added
- **New module `QDDSMM85QV010CGP`** — QSFP-DD 400GBASE-SR8, eight lanes at 850 nm, 26.5625 GBd PAM4, MPO-16 APC, 70 m OM3 / 100 m OM4, host RS-FEC. Thirty-seventh module.
- Its register: 4 rows, two with real OEM part numbers (Arista `QDD-400G-SR8`, Juniper `740-114928`). New OEM class `400gbase-sr8-qsfp-dd`.

### The part number is wrong, and this file has to withdraw a claim
- **Position 9 reads `Q`, four lasers, on an eight-lane module.** The datasheet says "8 channels full-duplex", the interface is 400GBASE-SR8 and the host side is 400GAUI-8. The legend's eight-laser code is `0`, which `QDDSSLOLOE010CGP` uses correctly.
- **How it happened is visible in the number itself:** `QDDSMM85QV010CGP` is `Q28SMM85QV010CGP` — the 100G SR4 module here — with `Q28` changed to `QDD` and nothing else touched. The two differ at positions 2 and 3 alone. Doubling the lane count never reached position 9.
- `reference/gbc-part-number-scheme.md` has said since it was written that **every module decodes without contradiction**. That is no longer true and the sentence is now qualified, the table row marked, and a new section added. Position 10 was the one position this file told readers not to trust; **two of the sixteen positions have now been caught carrying a value the datasheet contradicts, and both sit in the four characters that describe the optics.**
- Consequence: the scheme cannot tell SR4 from SR8 except through the form-factor field.

### The sensitivity is a formula, so no single budget is published
- The receiver sensitivity limit is **`Max(-6.5, SECQ - 7)`** dBm OMAouter — it moves with the transmitter. Against a clean transmitter it is -6.5 dBm and the budget is **2.0 dB**, which is what this record publishes with the condition attached.
- Against a transmitter at the 4.5 dB SECQ ceiling the limit becomes -2.5 dBm and the naive subtraction goes negative. **That is not published as a budget, and the record says why**: the -3.4 dBm stressed sensitivity already has the 4.5 dB SECQ applied, so pairing it with a worst-case transmitter double-counts; and a transmitter at the -4.5 dBm minimum OMAouter cannot carry 4.5 dB of TDECQ anyway, because the OMAouter-minus-TDECQ floor of -5.9 dBm caps it at 1.4 dB. The worst launch and the worst eye do not occur together in a compliant part.
- Contrast the SR4 sibling, where a **negative** uncoded budget **is** published — there both figures being subtracted are unconditional.

### The best datasheet in this dataset, on the electrical side
- Module output and module input specified separately at TP4 and TP1/TP1a, near-end and far-end eye symmetry mask widths and eye heights, far-end pre-cursor ISI ratio, three distinct current limits (steady state, sustained peak, instantaneous peak), and four return-loss limits cited to IEEE 802.3-2018 equations 83E-2, 83E-3, 83E-5 and 83E-6 plus IEEE 802.3bs 120E.3.4.1 for the stressed input test.
- It is also the **first GBC datasheet here that does not contradict itself on the receiver damage threshold** — 5 dBm per lane in both tables.
- Only encircled flux specification in the dataset: ≥86 % within 19 µm, ≤30 % within 4.5 µm.

### Product page
- **Fifth parallel module labelled "Duplex"**, after the DR4, SR4, 4xFR1 and PSM pages. This one is sixteen fibres.
- The page says only "MPO" and omits **MPO-16** and **APC**. That matters commercially: a buyer with MPO-12 UPC trunk cable from existing 100G plant cannot use this module.
- No receiver row — fourth module here with that gap.

### Smaller findings
- Modulation format row prints **V** in the unit column. Third stray V unit in this dataset.
- Receiver sensitivity row carries the unit **dB** where the quantity is in dBm.
- "Maximum power dissipation <10W" against a table maximum of 10 W — same mismatch as the 500 m DR1 sheet.
- The feature list names OM3 and OM4; the table also specifies **OM5**, at the same 100 m as OM4. OM5 buys nothing here, being a wideband-WDM grade on a single-wavelength parallel module.
- RoHS **2.0** — a fourth different RoHS phrasing across GBC sheets. No laser safety section at all, which for an 850 nm VCSEL array is worth querying.

## [0.51.0] - 2026-09-18

### Added
- **New module `Q28SSL0XXE080CGP`** — QSFP28 C-band DWDM on the 100 GHz grid, single wavelength, PAM4, EML, integrated FEC, sold as 80 km. Thirty-sixth module.
- Its register: **empty and typed `none-supplied`**, not "published empty" — see below.

### The 80 km in the title is an application class, not a reach
This is the most consequential finding in this dataset so far, and it comes entirely out of the datasheet's own numbers.

- **Power.** Budget is `-2 - (-8) = ` **6.0 dB**, or **5.0 dB** against the OSNR-32 dB sensitivity that applies on a real amplified line. C-band fibre runs about 0.20–0.25 dB/km, so 6.0 dB buys roughly **24 to 30 km of bare fibre** before a single connector or a 100 GHz mux/demux pair is counted. 80 km of fibre is on the order of 18 dB — three times the entire budget.
- **Dispersion.** Tolerance is **±30 ps/nm**. G.652 shows about 17 ps/(nm·km) near 1550 nm, so that is **under 2 km of standard fibre**. At 80 km the accumulated dispersion is around 1360 ps/nm — roughly **forty-five times** the stated tolerance.
- The datasheet is not hiding it: the feature list says "Up to 100km over SMF **(with DCM and EDFA)**", naming both pieces of line equipment. **The product title says 80 km and the Salumanus distance row says 80 km, and neither mentions either.** A buyer ordering a pair of these for an unamplified, uncompensated 80 km span has bought equipment that cannot work on it — not marginally, on both limits at once.
- Recorded as `derived.reach_reality_note`, `reach_note`, `optical_amplifier_note` and a `product_page_conflict` entry. The two fibre coefficients are labelled in the record as textbook figures, not datasheet values.
- **Do not compare this with `Q28SSLOLQL080CGP` on the reach figure.** That part is four LAN-WDM lanes with an SOA inside and a 30 dB budget, and it drives 80 km unaided. This is one carrier with 6 dB and no amplifier, meant to be dropped into a line system alongside many others. Same number in the title, different products.

### A part number sold with a field left blank
- The page sells this under the literal string `Q28SSL0xxE080CGP` and tells the buyer to state the channel when ordering. The datasheet's ordering table carries the same template row, `xxch 19x.x0THz`. The record id uppercases it to `Q28SSL0XXE080CGP`; `part_number_template` holds the printed form.
- **No channel list is published anywhere** — not the page, not the datasheet. This is the only record here describing a family with no enumerated members. For the O-band family the ordering table at least listed eight, and even there two more turned out to be sold.
- First part to exercise the `0xx` bandwidth form (100 GHz grid) against the `xxx` form the O-band family uses. New reference section.

### The register is typed `none-supplied`, deliberately
- The page carries a Kompatybilność heading and the supplied text ends right after it. That is **not** enough to call the list empty: `QDDSSMOBQE002CGP` is typed `vendor-published-list` with no records only because the page owner confirmed its emptiness separately. A heading at the very end of an extract cannot be told apart from an extract that stopped there.
- Left as `none-supplied` with that reasoning written down, to be upgraded once the page is checked. First use of that type in the current dataset.

### Smaller findings
- **Fourth self-contradiction on the damage threshold**: 5 dBm in the absolute maximum table, 4 dBm in the optical table. The conservative 4 dBm applies. On this sheet 4 dBm is also exactly the overload figure.
- **No TDECQ row at all**, where the O-band xWDM family gives 3.6 dB. A PAM4 transmitter with no published eye-closure penalty cannot be assessed against a stressed receiver.
- The absolute maximum table prints the operating case temperature range with the unit **V** — the same typo in the same row as on the O-band family sheet.
- The electrical section prints the heading "Receiver" twice, the second time over the low-speed signal block. Harmless layout slip.
- No laser safety section of any kind, where the O-band family cites IEC 60825-1:2014 and 21 CFR 1040.10.
- At `v.230427.02A` this is the most recent GBC revision in the dataset.

## [0.50.0] - 2026-09-18

### Added
- **New module `Q28SSLOCQD002CGE`** — QSFP28 CWDM4, 2 km, LC duplex, NRZ, DML + PIN, host FEC. Thirty-fifth module, and the **first part in this dataset whose number ends `GE`** rather than `GP`.
- Its register: 1 row.

### The vendor field turns out to separate products, not brand them
- `Q28SSLOCQD002CGE` is `Q28SSLOCQD002CGP` in all fourteen preceding characters — same module type, medium, rate, connector, CWDM bandwidth, four lasers, DFB/DML, 2 km, commercial. Only the suffix differs: `GP` GBC Photonics against `GE` GBC Photonics Ethernet Line. The legend has listed `GE` since this file began and nothing had used it.
- **Every transmitter figure the two datasheets share is identical** — total launch 8.5 dBm, per-lane average -6.5 to 2.5 dBm, OMA -4 to 2.5 dBm, ER 3.5 dB, SMSR 30 dB, ORL tolerance 20 dB, reflectance -12 dB, and the same six eye-mask coordinates. Unstressed sensitivity is -10 dBm OMA on both, so both give **6.0 dB** unstressed budget.
- **The difference is what the Ethernet Line sheet does not say.** No stressed receiver sensitivity, no stressed receive eye mask, no VECP, no J2/J4 jitter, no OMA-minus-TDP limit, and **no electrical characteristics table at all**. The gen.2 part's 3.3 dB stressed budget has no counterpart here and `stressed_oma_link_budget_db` is null with that stated. Nothing here shows the optics are worse — it means the part cannot be assessed against a stressed receiver, which is the figure that decides whether a real link closes.
- The compatibility evidence differs by more: **nineteen graded register rows against a published list of one.**
- Recorded as `line_comparison_note` on the new record, `sibling_note` on both, and a new section in `reference/gbc-part-number-scheme.md`. **The two-character suffix is a product-line boundary, not a brand stamp.**

### A second corrupted table
- **The transmitter Four Lane Wavelength Range table is garbage.** Its four rows read: λ1 minimum **900 nm**, λ2 maximum **10 nm**, λ3 typical **0.46 nm**, λ4 typical **95 nm**. None is a wavelength and no two belong to the same quantity. Transcribed verbatim under `printed_rows`, marked unusable, and **no transmit wavelength is derived from this document**. Second corrupted table here after the LR8 receiver page.
- The transmit grid is knowable from the part description, the product page, the CWDM code in the part number and the receiver table — but this datasheet does not state it, and `wavelengths_nm` on the record holds the **receiver** windows with that said plainly.

### The datasheet calls a CWDM4 part LR4
- The ordering row reads "QSFP28 **LR4** CWDM (1270/1290/1310/1330nm) 2km" while the front page of the same document says "QSFP28 CWDM4 Transceiver". LR4 is four LAN-WDM carriers at 1295.56 to 1309.14 nm over 10 km — neither the grid nor the reach. The CWDM4 OEM class file has warned since it was written that the two are confused in marketing copy; here it happens in a vendor ordering row.

### Three more printing defects
- The transmitter eye mask carries the unit **"mv"**; eye-mask coordinates are dimensionless. The numbers are right and identical to the gen.2 sheet's — only the unit is wrong.
- **LOS hysteresis is printed in dBm** with a range of 0.5 to 6. Hysteresis is a difference and belongs in dB; 6 dB is also unusually wide against the gen.2 sheet's 0.5 dB minimum.
- **Return loss is printed as a minimum of -26 dB** where the other GBC sheets print receiver reflectance as a maximum of -26 dB. Same magnitude, opposite convention.
- Also noted: supply current 1.06 A against 3.47 V is 3.68 W, above the advertised 3.5 W maximum. The two are not reconcilable at the extremes of both.

### Scope kept honest
- `100gbase-cwdm4-qsfp28` now states that **every `coding_status` in it comes from the gen.2 register and applies to that part only.** The new module is deliberately **not** added to its `gbc_modules`: none of those statuses is evidenced for it, and adding it would have quietly transferred nineteen gradings to a part with a one-row list.
- The Infinera part `TOM-100G-Q-CWDM4` now appears against both GBC parts — `compatible` for gen.2 from the register, `untested` here from a published list. Same part number, different evidence, different grade.

## [0.49.0] - 2026-09-18

### Added
- **New module `Q28SSLOBSE002CGP`** — QSFP28 single-lambda 100G-FR, 1310 nm, 2 km over SMF, LC duplex, host FEC required. Thirty-fourth module.
- Its register: 6 rows, all host rows `untested`, one with a real part number (Arista `QSFP-100G-FR`).
- OEM class `100g-fr1-qsfp28` with 4 part numbers, only the Arista row carrying a coding status.

### The single-lambda trio is complete, and the middle one is the best documented
- Three QSFP28 parts here now differ **only in the distance field**: `Q28SSLOBSE0-5CGP` (`0.5`, 500 m), this one (`002`, 2 km), `Q28SSLOBSE010CGP` (`010`, 10 km).
- Unstressed OMA budgets: **4.3 dB at 2 km, 6.8 dB at 10 km** — 2.5 dB of budget bought for five times the reach. The 500 m part publishes no optical table at all, so the series has a hole exactly at the shortest reach. That hole is in the document, not the product.
- The three disagree about their own pedigree for what the part number encodes identically: 2 km and 10 km claim the 100G Lambda MSA and no IEEE clause; 500 m claims IEEE 802.3cd and no MSA. And GBC writes DR1, FR1, LR1 where neither the MSA nor any OEM part number carries a digit.

### It pairs with the 4x100G-FR1 breakout, and the datasheets say so
- `QDDSSMOBQE002CGP` is a QSFP-DD carrying four independent 100G-FR lanes. Per lane its optics match this part across **nine figures**: transmit OMAouter window, both OMAouter-minus-TDECQ limits, TDECQ ceiling, SMSR, extinction ratio, optical return loss tolerance, damage threshold and receive OMAouter maximum. A 400G QSFP-DD at one end and four of these at the other is a link both documents support.
- Two conditions recorded on both records. An **MPO to four LC duplex breakout harness** is required — one end parallel, the other duplex. And the sensitivities are not comparable: the breakout publishes a **stressed** OMAouter sensitivity of -2.5 dBm, this part an **unstressed** -4.5 dBm with no stressed figure, so budget the pair on the stressed number.
- One commercial asymmetry worth knowing before quoting: the breakout has **no published coding list at all** (settled in 0.37.0) while this part has six rows. The two ends of that link are not equally orderable against a named host.

### The PAM4 eye figures: two sheets now, so it is house style
- Release 0.30.0 flagged the 10 km sheet's electrical table for pairing a "@TP4, all 3 PAM4 eyes" annotation with 0.57 UI and 228 mV — figures this dataset holds as NRZ values elsewhere — and called one of the two carried over from another document. **This sheet carries the identical pairing.** Two documents, so it is GBC's house figure rather than a one-off slip.
- The same table still supplies a reason to doubt it, using only its own numbers: receiver differential output amplitude is capped at **900 mVpp**, and three PAM4 eyes inside that envelope leave roughly **300 mV** of nominal level spacing, so a guaranteed **228 mV** opening on every eye allows about **72 mV** for all noise, jitter and ISI combined. Close to the arithmetic ceiling the page sets for itself. Recorded as printed and unresolved on both records — this dataset can show the pair sits awkwardly, not which half is wrong.

### Smaller findings
- The transmitter differential input swing of 900 mVpp is printed in the **Minimum** column here and in the **Typical** column on the 10 km sheet. Recorded as printed on each, with the disagreement noted rather than resolved.
- Note 4 is orphaned in the same place as on the 10 km sheet: it defines transmitter reflectance and is attached to the optical return loss row, with no reflectance row in the table.
- This sheet cites **no laser safety standard and no safety certification**, where the 500 m sibling names TUV / UL / FDA and the O-band xWDM family names IEC 60825-1:2014. Recorded as absence on the page, not absence of certification — but it cannot be quoted from here.
- The only GBC document in this dataset whose copyright year and revision date agree: both 2020.

### Cross-references
- `100g-lr1-qsfp28` and `100g-dr1-qsfp28` descriptions now point at the FR class and at each other; the `QSFP-100G-FR` rows in the LR1 class, marked variant "not LR", have the class they belong to.
- `reference/gbc-part-number-scheme.md`: decode row added, and the distance-field family paragraph rewritten around three members instead of two.

## [0.48.0] - 2026-09-18

### Added
- **New module `Q28SSL093E025CGP`** — channel 93 of the O-band xWDM family at 1305.72 nm. Thirty-third module, and a **tenth** channel in a family the datasheet still describes as eight.
- Its register: 4 rows, all `untested`, no native row.

### A second channel outside the ordering table, and a correlation worth stating carefully
- Like channel 83 in 0.47.0, this part is sold, has a product page, and **the datasheet linked from that page does not list it.** 1305.72 nm is the midpoint of channels 91 and 95 — exactly 1305.715, rounded up in the last digit — with half-steps of 200.6 and 198.5 GHz, the spacing the feature list names.
- **Both non-catalogue channels carry the same reduced list form: four hosts, no Juniper, no native GBC row. No catalogue channel does.** Two out of two.
- The hosted document identifiers support the obvious mechanism: the eight catalogue channels carry ids 13975 to 13982 **in channel order**, and channels 83 and 93 carry 13983 and 13984 — appended after the original run. These pages were built later, and built thinner.
- **It is recorded as a hypothesis and used for nothing.** Two points are two points, and this family has overturned its own reading five times: 0.33.0 proposed one shared list, 0.40.0 and 0.41.0 called 95 a lone outlier, 0.43.0 called the split four against three, 0.45.0 called it settled at three forms on a closed set of eight, 0.47.0 found a ninth channel and a fourth form. No register is filled from it.

### Five more grid slots, named as arithmetic
- The 200 GHz grid across the catalogue span has seven skipped slots. Two are now known products. The other five sit near **1296.68, 1298.92, 1303.44, 1307.99 and 1310.29 nm**, and nothing in this dataset says whether GBC sells them. They are recorded in `channel_grid_note` as arithmetic, explicitly not as products — a list of things to ask GBC about, not to quote.

### Grid label, with ten pages
- Channel 93 is 1.14 nm above the LAN-WDM lane at 1304.58 nm, so its "Lan-WDM" row is false. Tally across ten pages: true on the four on-grid channels (71, 81, 91, 101), false on the six off-grid ones (75, 83, 85, 93, 95, 105). The wavelength row carried no figure on all ten.

### Changed
- `wdm_family`, `family_list_note`, `receiver_note`, `derived.channel_grid_note` and the per-channel `product_page_conflict` notes rewritten across all ten records; all ten register descriptions refreshed.
- `reference/gbc-part-number-scheme.md`: decode row extended, and the ordering-table note rewritten around both non-catalogue channels and the document-id evidence.

## [0.47.0] - 2026-09-18

### Added
- **New module `Q28SSL083E025CGP`** — channel 83 of the O-band xWDM family at 1301.18 nm. Thirty-second module, and a **ninth** channel in a family this dataset has been calling eight since release 0.30.0.
- Its register: 4 rows, all `untested`.

### The datasheet does not list the part it is supplied for
- The document Salumanus links from this channel's product page is the same family datasheet, `v.220519.01A`, and **its ordering table has no row for `Q28SSL083E025CGP`**. Eight channels are listed; this is not one of them.
- 1301.18 nm is nevertheless a real grid channel: the midpoint of channels 81 and 85 computes to 1301.18000 nm exactly, and each half-step is 200.3 and 199.9 GHz — **the 200 GHz spacing the datasheet's own feature list names**. The ordering table enumerates every second channel of that grid; this one sits on a skipped slot.
- So the ordering table is not the catalogue, and **other intermediate channels may exist that nothing here has seen.** Recorded as `datasheet.coverage_note`.
- One consequence had to be handled carefully. The optical table prints "See Ordering Information" for the centre wavelength, and this part is not in that table — so **the datasheet gives no wavelength for this module at all**. 1301.18 nm rests on the product page title alone, and `wavelengths_note` says so. Every other figure is applied from a family document that states one parameter set for the family, which is defensible; that one is not.

### A fourth list form, and the first list with no manufacturer
- Channel 83 lists four hosts: Ciena, Cisco, Edgecore, Huawei. **No Juniper row, and no native GBC Photonics row.** Every other page in the family carries a native row and eight of nine name the module's own part number in it.
- This is the only list in the whole dataset that names host vendors and omits its own manufacturer. No native row was invented for it; the absence is recorded as a note on the register instead.
- The family's nine lists now take four forms: six vendors (71, 75, 91, 105), plus Infinera (81, 85, 95), plus Arista (101), and this one. **Channels 81, 83 and 85 are three consecutive 200 GHz channels carrying three different forms.**
- Release 0.45.0 called the family settled at three forms on a closed set of eight. It was neither settled nor closed. That is the fifth time the reading of this family has changed as pages arrived, and the reason every register here is filled from its own page or left alone.

### The grid label, with nine pages
- Channel 83 is 1.13 nm above the LAN-WDM lane at 1300.05 nm — the closest miss in the family, and still a whole 200 GHz channel away, so its page's "Lan-WDM" row is false.
- Tally across nine pages: true on the four on-grid channels (71, 81, 91, 101), false on the five off-grid ones (75, 83, 85, 95, 105). The wavelength row carried no figure on all nine.

### Changed
- `wdm_family`, `family_list_note`, `receiver_note`, `derived.channel_grid_note` and the per-channel `product_page_conflict` notes rewritten across all nine records.
- `reference/gbc-part-number-scheme.md`: decode row extended, and a note that the three-digit bandwidth field took `083` exactly as it takes `081` — the scheme accommodated a channel its own datasheet's ordering table does not. **An ordering table is not a catalogue.**

## [0.46.0] - 2026-09-18

### Added
- **New module `Q28SSMOBQD002CGP`** — QSFP28 parallel single-mode, four lanes at 1310 nm on MPO, 2 km, NRZ, DML + PIN, host FEC required. Thirty-first module.
- Its register: one row. No OEM class file — the list names no part numbers at all.

### A third state for a published list
- A full list here names six or seven host vendors. `QDDSSMOBQE002CGP` publishes a compatibility section with nothing in it, not even a native row — settled in 0.37.0 as a published empty list. **This page publishes the native GBC row and writes N/A where the part number goes.**
- The native row is graded `untested`, not `compatible`. On every other list the native row earns `compatible` by naming the part it codes for; this one names nothing. The factory default presumably works — it is the factory default — but nothing published says so, and the register should not claim more than the page does.

### The standards claim does not resolve
- The feature list reads "Compliant to IEEE 802.3bm 100GBASE PSM IR4". **That string does not name anything this dataset can verify.** IEEE 802.3bm is the multimode 100GBASE-SR4 amendment; there is no IEEE PMD named PSM, parallel single-mode 100G being an MSA arrangement; and IR4 is not an IEEE 100G designation in anything held here.
- The reach compounds it. The 100G PSM4 MSA — the document this module's shape belongs to — is a **500 m** specification, and this part claims 2 km. So it is not a PSM4 MSA module either, whatever the market calls the shape.
- Recorded as printed, `ieee` left null, with the reasoning stated. The practical consequence for a buyer: pairing this with another vendor's 500 m PSM4 part over 2 km is underwritten by no document. Worth asking GBC what the intended reference is before quoting it.

### Four datasheet defects
- The **transmitter eye mask row prints its own placeholder**: the cell reads `{X1,X2,X3,Y1,Y2,Y3}` where six numbers belong. The mask is unspecified. Recorded null.
- The extinction ratio row **points at a note 2 that does not exist** — only note 1 is printed. Second orphaned note reference here, after the LR1 sheet's note 4.
- The applications list claims **InfiniBand QDR and DDR**, which are 40 Gb/s and 20 Gb/s QSFP-generation rates. This is a QSFP28 at 25.78125 Gb/s per lane and the operating conditions table gives that one rate. Reads as carried over from a QSFP+ document.
- **No receiver overload figure.** The receiver is guaranteed undamaged to +3.0 dBm and guaranteed to work at -12.0 dBm, with nothing said between. The shortest workable link is unspecified.

### Product page: the Duplex label again
- The page prints "Typ modułu: Duplex" and "Typ transmisji: Duplex" for a four-lane parallel module, two rows above a connector row that correctly says MPO. A buyer reading those rows and ordering LC patch cords gets a module that cannot be connected. **Fourth parallel part in this dataset labelled Duplex**, after the DR4 and SR4 pages.

### Three 2 km parts, none interoperable
- `Q28SSLOCQD002CGP` is CWDM4 on an LC pair, four wavelengths multiplexed. This module is one wavelength on eight fibres. `QDDSSMOBQE002CGP` is 400G DR4, also parallel MPO. The part numbers say it: this one and the CWDM4 differ only at the connector position (`M` against `L`) and the bandwidth field (`OB` against `OC`); this one and the DR4 differ only at module type (`Q28` against `QDD`) and laser type (`D` against `E`). Recorded as `interoperability_note`.
- The 8.0 dB budget derived here is **not** comparable with the CWDM4's 6.0 dB: both of this datasheet's power figures are printed without a qualifier — neither says average or OMA — where the CWDM4's are labelled OMA. The apparent 2 dB advantage should not be quoted.

### Reference file
- New legend revision `v.221026.01L` recorded. It settles an open point: its distance list carries `0.5`, `007` and `020`, the three codes `v.201029.02H` omits, so that omission belongs to one revision and not to the QSFP28 series.
- Three breakout module-type codes added: `Q05`, `Q55`, `QQ2`. No part here uses them.
- Fixed an inconsistency in this file: the Bandwidth row of the fields table omitted the `75` GHz tunable code that the tunable section discusses and `QDDSSL75TEDSHCGP` actually uses.
- Flagged six codes that read differently across legend copies (`Q0D`/`Q2D`, `Q4D`/`4QD`, `00`/`80`). No module depends on which reading is right, so they are flagged rather than picked.

## [0.45.0] - 2026-09-18

### Added
- Coding register for `Q28SSL101E025CGP`, channel 101 — the last unread page of the O-band xWDM family: **7 rows, including Arista**, from the product page list read 2026-09-18. All host rows `untested`. Replaces the empty register published in 0.30.0.
- **Every register in the dataset now has records**, except `QDDSSMOBQE002CGP`, whose list is published empty rather than missing — settled in 0.37.0.

### A third form, on the last page read
- The family's eight lists take **three** distinct forms, not one and not two. Four channels (71, 75, 91, 105) name six vendors. Three (81, 85, 95) add Infinera. One — 101 — adds **Arista instead**, and is the only page in the family to name Arista at all, and the only seven-vendor page without Infinera.
- Nothing about the channels predicts the form. Not the grid: 81 and 101 are on LAN-WDM lanes, 85 and 95 are not, and both groups appear in both seven-vendor forms and the six-vendor one. Not a contiguous band: 81 and 85 are adjacent and both add Infinera, while 91 sits between 85 and 95 and adds nothing.
- **This closes the question the dataset has been arguing with itself about since 0.33.0.** The reading changed three times as pages arrived: 0.33.0 suggested one shared list, 0.40.0 and 0.41.0 called 95 a lone outlier, 0.43.0 called the split four against three. Every one of those was a count of whichever pages had turned up. The last page carries a form no other page has — so every majority this family showed along the way would have produced a wrong record if it had been used to fill an empty register. Seven registers were held empty on that reasoning and all seven were right to be.

### The grid label, settled with the full set
- Channel 101 at 1309.14 nm is a LAN-WDM lane, so its page's "Lan-WDM" row happens to be true.
- With all eight read: the row is printed unchanged on every page and comes out **true on exactly the four on-grid channels (71, 81, 91, 101) and false on the four off-grid ones (75, 85, 95, 105)**. Four and four. A buyer matching these modules to a LAN-WDM multiplexer on the strength of that row will be right half the time.
- The wavelength row carried no figure on all eight pages — "Lan-WDM nm" against a number printed in the page title, eight times out of eight.

### Changed
- `family_list_note`, `receiver_note` and `product_page_conflict` rewritten on all eight channel records to the complete picture rather than a running count. The per-channel conflict notes now give each channel's own distance from the grid.
- All eight register descriptions rewritten; the Infinera notes on 81, 85 and 95 now name channel 101's Arista row as the other seven-vendor form.
- `reference/gbc-part-number-scheme.md`: corrected the claim that the four off-grid channels "fall midway between" LAN-WDM lanes — channel 105 at 1311.43 nm sits 2.29 nm above the highest lane, outside the grid rather than between two lanes. Added that the eight parts share every datasheet parameter but not their compatibility lists.

## [0.44.0] - 2026-09-18

### Added
- **New module `Q28SSLOBSE0-5CGP`** — QSFP28 single-lambda 100GBASE-DR, 1310 nm, 500 m over SMF, LC duplex, host FEC required. Thirtieth module in the dataset. Printed part number is `Q28SSLOBSE0.5CGP`; the id substitutes a hyphen for the full stop, as `QDDSSMOBQE0-5CGP` already does.
- Coding register for it: 7 rows from the product page list read 2026-09-18, all host rows `untested`. Two carry real OEM part numbers — Arista `QSFP-100G-DR` and Juniper `740-088322 (QSFP-100G-DR)` — which is unusual for a published list here.
- OEM class `100g-dr1-qsfp28` with 5 part numbers. Only the Arista and Juniper rows carry a coding status; Cisco's two and Huawei's are the same interface with no coding recorded for this module, so `coding_status` is null rather than guessed.

### The thinnest datasheet in the dataset, and what that costs
- Three pages: feature list, absolute maximum ratings, recommended operating conditions, and the generic part-number legend. **There is no optical characteristics table and no electrical characteristics table.** No launch power, no OMA, no extinction ratio, no TDECQ, no SMSR, no sensitivity, no overload, no LOS thresholds, no reflectance.
- Consequence: `derived` is empty. No link budget, no TDECQ-adjusted budget, no back-to-back check. This is the only module here with nothing derived, and the reason is the source document. Recorded as `datasheet.completeness_note` rather than left to be inferred from absent fields.
- A buyer can compare the 10 km sibling against a standard on paper and cannot do the same for this part. Worth asking GBC Photonics for a complete sheet.
- Two figures had to be left out rather than borrowed: the 1310 nm centre wavelength has no tolerance on this document, and the 53.125 GBd PAM4 carrier is not printed. Neither was carried across from the 10 km sibling — a shorter-reach part is not obliged to hold the same window. PAM4 itself comes from the product page; the datasheet never uses the word.

### One interface, three names again
- The description calls it DR1. IEEE 802.3cd writes 100GBASE-DR and the 100G Lambda MSA writes 100G-DR — neither with a digit, and none of the five OEM part numbers in the new class file carries one. The same muddle affects the 10 km sibling (GBC LR1, IEEE 100GBASE-LR1, MSA 100G-LR).
- The two siblings also disagree about their own pedigree: the 10 km sheet claims the 100G Lambda MSA and no IEEE clause; this one claims IEEE 802.3cd and no MSA. The part-number scheme encodes them identically.

### Cross-references
- `100g-lr1-qsfp28` lists `QSFP-100G-DR` for Arista, Cisco, Juniper and Huawei as variants marked "not LR". Its description now points at the DR class those rows actually belong to.
- `reference/gbc-part-number-scheme.md`: decode row added, and a new paragraph on the fifth family separated by the distance field alone. It is the first such pair where the claim that the distance field is "where a transmitter and a receiver get better" **cannot be checked** — the 500 m sheet has no optics to compare.

### Notable for its absence
- The product page for this module carries no defect. Temperature, distance, wavelength, connector and modulation all agree with the datasheet. After seven consecutive O-band pages with a false or empty grid row, that is worth recording. It does omit the receiver row — the second module here whose page does, and the other is its 10 km sibling.

### Still empty
- One register of 30 modules: O-band channel 101. `QDDSSMOBQE002CGP` also has no records, but that is a published empty list rather than a missing one — settled in release 0.37.0.

## [0.43.0] - 2026-09-18

### Added
- Coding register for `Q28SSL085E025CGP`, channel 85 of the O-band xWDM family: **7 rows**, including Infinera, from the product page list read 2026-09-18. All host rows `untested`, native GBC row carrying this channel's own part number. Replaces the empty register published in 0.30.0.

### Four against three — there is no default form
- Seven of the eight pages are now read. Channels 81, 85 and 95 carry seven vendors; channels 71, 75, 91 and 105 carry six. The split is close to even, and the six-vendor list was never a family default.
- The placement still answers to nothing. **Not the grid**: 81 is on a LAN-WDM lane, 85 and 95 are not. **Not a contiguous band**: 81 and 85 are adjacent and both carry the Infinera row, while 91 sits between 85 and 95 and does not. The datasheet gives all eight channels one identical parameter set and explains none of it.
- Channel 101 is the last unread page. On four-to-three evidence with no discernible rule it is close to a coin toss, and it stays empty.
- This is the second release in a row to overturn how the family looked. 0.42.0 retired "95 is a lone outlier"; this one retires "the six-vendor form is the norm". Both readings were counts of whichever pages had arrived, and each one would have produced wrong registers had it been used to fill the empty ones.

### The grid label is now wrong more often than right
- Channel 85 at 1302.31 nm sits midway between two LAN-WDM lanes, 2.26 nm above 1300.05 and 2.27 nm below 1304.58. Its page carries the same "Lan-WDM" row, and here it is false.
- Across seven read pages: true on 71, 81 and 91, false on 75, 85, 95 and 105. Printed unchanged every time, and now wrong on four pages of seven.
- The wavelength row again carries no figure, reading "Lan-WDM nm" against 1302.31 nm in the page title. Seventh page in a row.

### Changed
- `family_list_note` rewritten on all seven read channels; `receiver_note` on all eight now cites seven read pages for the APD detector.
- The Infinera rows on channels 81 and 95 now name all three channels that carry the vendor.

### Still empty
- One register of 29 modules: O-band channel 101. `QDDSSMOBQE002CGP` also has no records, but that is a published empty list rather than a missing one — settled in release 0.37.0.

## [0.42.0] - 2026-09-18

### Added
- Coding register for `Q28SSL081E025CGP`, channel 81 of the O-band xWDM family: **7 rows**, including Infinera, from the product page list read 2026-09-18. All host rows `untested`, native GBC row carrying this channel's own part number. Replaces the empty register published in 0.30.0.

### Channel 95 was never the outlier — correcting 0.40.0 and 0.41.0
- Those two releases described channel 95 as a lone anomaly against an otherwise uniform six-vendor family, on four then five read pages. **Channel 81 carries the same seven vendors.** Two of the six read pages take the seven-vendor form and four take the six-vendor form — a third of what has been read, not a stray.
- The counts in those releases were right; the reading built on them was an artefact of which pages happened to arrive first. Withdrawn here and in the register descriptions of all five earlier channels.
- **Nothing separates the two groups.** Channel 81 sits on a LAN-WDM lane and channel 95 does not, so it is not a grid property. They are not adjacent, not a parity class, and the datasheet gives all eight channels one identical set of parameters. Two Infinera channels cannot support a rule; any periodicity read off them would be numerology.
- Channels 85 and 101 stay empty. They could fall either way, and this release is the reason that refusal was worth holding: had the empty registers been filled from the majority at any point since 0.33.0 — which was on the table then — channel 81 would now be wrong, and wrong in the direction that loses a vendor a customer could have ordered against.

### The grid label: three true, three false
- Channel 81 at 1300.05 nm is a LAN-WDM lane, the same wavelength as lane 1 of every LAN-WDM LR4 module here, so its page's "Lan-WDM" row happens to be true. Across six read pages the row is now true on 71, 81 and 91 and false on 75, 95 and 105 — an even split, printed unchanged every time. It is boilerplate and says nothing about the channel being sold.
- The wavelength row again carries no figure, reading "Lan-WDM nm" against 1300.05 nm in the page title. Sixth page in a row.

### Changed
- `family_list_note` rewritten on all six read channels; `receiver_note` on all eight now cites six read pages for the APD detector.
- The Infinera row on channel 95 no longer calls itself the single entry showing the lists are not uniform.

### Still empty
- Two registers of 29 modules, O-band channels 85 and 101. `QDDSSMOBQE002CGP` also has no records, but that is a published empty list rather than a missing one — settled in release 0.37.0.

## [0.41.0] - 2026-09-18

### Added
- Coding register for `Q28SSL075E025CGP`, channel 75 of the O-band xWDM family: 6 rows from the product page list read 2026-09-18, all host rows `untested`, native GBC row carrying this channel's own part number. Replaces the empty register published in 0.30.0.

### Four lists agree, one still does not
- Fifth of eight channel pages read. Channels 71, 75, 91 and 105 now carry identical six-vendor lists; channel 95 alone carries seven, adding Infinera.
- **Four agreeing lists still do not license filling channels 81, 85 and 101.** The argument has not changed since 0.40.0 and does not get stronger by repetition: 95 is a read page that differs, with nothing on it to explain why. Until a channel's own page is read, its register stays empty.

### The grid label, now three false instances against two true
- Channel 75 at 1297.80 nm sits almost exactly midway between two LAN-WDM lanes — 2.24 nm above 1295.56 and 2.25 nm below 1300.05. Its page carries the same "Lan-WDM" row, and here it is simply false.
- All five read pages print that row unchanged: true on 71 and 91, false on 75, 95 and 105. This confirms from five instances what 0.40.0 concluded from four — one boilerplate line repeated across the family, carrying no information about the channel being sold. A buyer taking it at face value will order the wrong multiplexer on four of the eight channels.
- The wavelength row again carries no figure, reading "Lan-WDM nm" where the title of the same page gives 1297.80 nm. Fifth page in a row.

### The derived datasheet URL holds, fifth time
- The datasheet copy supplied for this channel is the file this dataset already cited for it: identifiers `13976-100000-33358`, matching character for character the URL derived in release 0.30.0 from the channel-to-identifier pattern rather than read from the page. Same family document, revision `v.220519.01A`.

### Changed
- `receiver_note` on all eight channels now cites five read pages for the APD detector. The datasheet still names no detector at all.

### Still empty
- Three registers of 29 modules, all O-band channels: 81, 85 and 101. `QDDSSMOBQE002CGP` also has no records, but that is a published empty list rather than a missing one — settled in release 0.37.0.

## [0.40.0] - 2026-09-18

### Added
- Coding register for `Q28SSL071E025CGP`, channel 71 of the O-band xWDM family: 6 rows from the product page list read 2026-09-18, all host rows `untested`, native GBC row carrying this channel's own part number. Replaces the empty register published in 0.30.0.

### Channel 95 is the outlier, not the pattern
- This is the fourth of eight channel pages read. Channels 71, 91 and 105 now carry identical six-vendor lists; channel 95 alone carries seven, adding Infinera.
- Release 0.39.0 killed the idea that the family shares one list. Channel 71 narrows what remains: the difference is confined to a single channel out of four read, not spread across the family.
- **That still does not license filling the four unread channels.** Three agreeing lists are three data points, and 95 is the standing proof that a channel can differ with nothing on the page to explain why. Channels 75, 81, 85 and 101 each need their own page and stay empty.
- `family_list_note` rewritten on all four read channels; the 91, 95 and 105 register descriptions updated to count four pages instead of three.

### The grid label is boilerplate — settled
- Channel 71 at 1295.56 nm sits exactly on the lowest LAN-WDM lane, the same wavelength as lane 0 of every LAN-WDM LR4 module in this dataset, so its page's "Lan-WDM" row happens to be true.
- All four read pages print that row unchanged: true on 71 and 91, false on 95 and 105. Four identical instances across channels where it alternates between right and wrong make it one boilerplate line repeated across the family, not a per-channel statement. Recorded as such on the channel 71 record.
- Being on the grid does not make this module an LR4 lane either: LR4 is four lanes of 25.78 Gb/s NRZ, this is one lane of 103.125 Gb/s PAM4. Noted on the record, because the coincidence invites exactly that mistake.
- The wavelength row again carries no figure, reading "Lan-WDM nm" where the title of the same page gives 1295.56 nm. Fourth page in a row.

### Changed
- `receiver_note` on all eight channels now cites four read pages rather than one for the APD detector. The datasheet still names no detector; this remains the vendor filling a gap its own datasheet left.

### Still empty
- Four registers of 29 modules, all O-band channels: 75, 81, 85 and 101. `QDDSSMOBQE002CGP` also has no records, but that is a published empty list rather than a missing one — settled in release 0.37.0.

## [0.39.0] - 2026-09-18

### Added
- Coding register for `Q28SSL095E025CGP`, channel 95 of the O-band xWDM family: 7 rows from the product page list read 2026-09-18, all host rows `untested`, native GBC row carrying this channel's own part number.

### The family does not share one list, and now we know
- Release 0.33.0 found the channel 91 and channel 105 lists identical vendor for vendor and suggested the eight channels might share a single list. I offered to close the remaining six registers on that basis if it were confirmed.
- **Channel 95 refutes it.** Its list carries seven vendors where those two carry six: it includes Infinera, which neither of them lists. Whether that is real coding coverage or an incomplete page on the other two, the lists do not say — but the suggestion is dead either way.
- The remaining five channels cannot be filled by extrapolation and each needs its own page. Recorded as `family_list_note` on all three read channels, and the two earlier registers have had the "suggests one shared list" wording replaced.

### The grid mislabel, third instance
- Channel 95 at 1306.85 nm is 2.27 nm from the nearest LAN-WDM lane, and its page carries the same "Lan-WDM" row. Two of the three pages read from this family print that label on a channel where it is false; the third, channel 91, prints it on one where it happens to hold. The wavelength row again gives no figure, reading "Lan-WDM nm" where the title of the same page gives the number.

### Still empty
- Five registers of 29 modules, all O-band channels: 71, 75, 81, 85 and 101. `QDDSSMOBQE002CGP` also has no records, but that is a published empty list rather than a missing one — settled in release 0.37.0.

## [0.38.0] - 2026-09-18

### Added
- Module `Q28SSLOLQE040CGP` (GBC Photonics QSFP28 100G-4WDM-40, four LAN-WDM lanes, EML + APD, 40 km) from datasheet v.210316.02H, with its coding register — 11 host rows plus the native GBC coding, the **richest published list in this dataset** at seven part numbers — and `data/oem-modules/100g-4wdm-40-qsfp28.json`. Twenty-nine modules.
- Unlike eLR4 and ZR4, the neighbouring reaches in this family, this one has a real document behind its name: the 4-Wavelength WDM MSA, claimed explicitly. The product title calls it ER4, the industry shorthand; the datasheet uses both.

### The laser field again, on a different page
- The product code and datasheet read `Q28SSLOLQE040CGP`, with `E`. The GBC Photonics row of its own compatibility list reads `Q28SSLOLQD040CGP`, with `D` — DFB/DML, against a datasheet that says EML+APD. Position 10 and nowhere else.
- That is the **second independent instance**, after `Q28SSLOLQL080CGP` whose key features line writes `E` where its product code writes `L`. Two pages, two different wrong letters, one field. Recorded in the reference file: position 10 is where these part numbers get written wrong, and a number copied from anywhere but the product code needs checking before it reaches an order form.

### Attenuate before connecting, again
- Damage threshold **-2.5 dBm**, which is this module's own minimum average launch power. A direct connection sits at the damage limit at its most favourable and above it everywhere else; 1 dB of attenuation is needed at minimum launch and 10 dB at maximum before the receiver will even work.
- Third module in this dataset that must not be plugged into itself, after the O-band xWDM family and the 80 km ZR4.

### The LAN-WDM family, end to end
- With this part the family reads 7.3 dB at 10 km, 11.6 dB at 20 km, **19.0 dB at 40 km** and 30.0 dB at 80 km, on one wavelength plan, one electrical interface and one connector. Doubling the reach costs between 4 and 11 dB each time, paid in three places: a harder transmitter, a better receiver, and — from 40 km onwards — a switch from PIN to APD and a host-FEC dependency the 10 and 20 km parts do not have.
- Smaller differences worth noting: transmitter reflectance is -26 dB here against -12 dB on the 10 and 20 km parts, TDP rises to 3.0 dB from 2.2, and the extinction ratio minimum to 4.5 dB from 4.0.
- The receiver block again heads its wavelength rows "Transmit wavelengths", exactly as on the 80 km ZR4 datasheet.

### Still empty
- Six registers, of 29 modules, all six O-band channels.

## [0.37.0] - 2026-09-18

### A published empty list is not the same as no list
- Release 0.30.0 recorded that the compatibility section on `QDDSSMOBQE002CGP`'s product page appeared with nothing under it, and deliberately kept the register typed `none-supplied` because it could not be told whether the section was genuinely empty or the reading incomplete. It has now been confirmed empty.
- The register is retyped `vendor-published-list` with no records. The distinction carries weight: a list that was never read tells you nothing, a list that is published and blank tells you the vendor advertises no coding for this part.
- **Two independent sources agree on the absence.** The page section is empty, and the module is missing from the coding register snapshot of 2026-07-03 that backs six other modules here. Not even the native GBC Photonics row appears, which every other list in this dataset carries in some form.

### The sibling makes the gap stark
- `QDDSSMOBQE0-5CGP`, one character away in the distance field, has **six** codings from the register snapshot, five of them with row ids: Cisco, Edgecore, Infinera, Juniper, UfiSpace and the native GBC coding. Two parts from one family, one comprehensively coded and one not coded at all as far as anything published shows.
- The consequence is narrow and stated on the module record: this part cannot be ordered coded for a named host on published information. That is a question for the manufacturer and not an inference to draw from the sibling — coding identifies a part number to a host, and these are two part numbers.

### Still empty
- Six registers, of 28 modules, and all six are O-band channels: 71, 75, 81, 85, 95 and 101. Channels 91 and 105 are done and their lists are identical, so confirming that the family shares one list would close all six at once.

## [0.36.0] - 2026-09-18

Three datasheets arrived together and all three modules are now recorded. The dataset holds **28 modules**.

### Added
- `Q28SSLBBWE040CGP` (QSFP28 100G-ER1-40 BiDi B-side, 40 km) from datasheet v.240802.01L — the same revision as the A-side and identical to it in every parameter but the two wavelengths. **All three BiDi pairs are now complete**, and the validator checks every mirror.
- `QDDSSLOCQE002CGP` (QSFP-DD 400G-FR4, four CWDM lanes on duplex LC, 2 km) from datasheet v.210105.01E, with 4 OEM part numbers.
- `QDDSSLOLOE010CGP` (QSFP-DD 400GBASE-LR8, eight LAN-WDM lanes, 10 km) from datasheet v.210331.01H, with 1 OEM part number.
- Registers for all three, from the product page lists held since 2026-09-18.

### The LR8 receiver table cannot be read, and nothing from it is recorded
- Its row labels and values do not correspond, and at least six rows carry a unit or a sign impossible for the quantity named: a second row headed "Signaling speed per lane" carrying dBm, a "Center wavelength" carrying 5.7 dBm, a damage threshold in dB, a reflectance of -25.1 dBm in the Minimum column, a stressed sensitivity of 0.5 dB, and a stressed eye closure of **-26 dB** where SECQ is a positive penalty of a few dB.
- Two sensitivity figures are given and they disagree by roughly 6.5 dB: a row reading -11.1 dBm, and a note giving `RS = max(-6.6, SECQ-8)` dBm at BER 2E-4.
- An offset of two rows between labels and values makes several land plausibly — 5.7 dBm matching the transmitter's OMA maximum, -26 dB matching a reflectance — but that is a reconstruction, and reconstructing a receiver specification from a misprinted table is the one thing this dataset exists not to do. Every row is transcribed verbatim under `printed_rows` so the claim can be checked, marked not to be used as parameters.
- **No link budget is derived.** The transmitter side is sound — 0.2 to 5.7 dBm OMA per lane, TDECQ capped at 3.1 dB, tighter than the 3.4 dB the four-lane parts allow — and only the receiver end is unknown. A corrected page is needed from the manufacturer.
- The transmitter table has its own defect, milder: the unit column is shifted, so launch powers carry "dBm dB" and SMSR carries "dB ps". There the labels and values do correspond, so it is readable and is transcribed with units corrected.

### The FR4 datasheet settles the correction made in 0.35.0
- Its part description reads "QSFP-DD FR4 **CWDM** (1270/1290/1310/1330nm)". Release 0.17.0 had recorded that 400GBASE-FR4 uses LAN-WDM; 0.35.0 corrected that from the product page; the datasheet now says it in the part number's own description.
- Same budgets as the parallel 4xFR1 part at the same 2 km — 4.3 dB unstressed, 2.3 dB stressed, on both. Two modules reaching the same distance with the same margin by different means, one multiplexing four CWDM lanes onto a pair and one running a wavelength on each of four pairs. When the budgets match, the fibre plant is the whole of the decision.

### The eight-laser code, confirmed against its datasheet
- Release 0.34.0 decoded `QDDSSLOLOE010CGP` from sixteen characters alone and concluded 400GBASE-LR8. The datasheet claims exactly that, in IEEE terms — an explicit compliance claim, unusual among the QSFP-DD parts here, which otherwise claim an MSA or nothing.
- Its lanes 4 to 7 are the LAN-WDM grid the 100G LR4 modules carry, to the hundredth of a nanometre; lanes 0 to 3 extend it down to 1273.54 nm.

### An OEM class file cannot span both halves of a BiDi pair
- Adding both 40 km halves to one `gbc_modules` list failed validation, correctly: the validator requires every part number in a class file to appear in the register of every module listed, and the two halves carry disjoint OEM numbers. Split into an A-side file and a B-side file. Ordering the wrong half is the mistake these records exist to prevent, and the tooling refuses to blur them.

### Still empty
- Seven registers, of 28 modules: `QDDSSMOBQE002CGP` and six O-band channels.

## [0.35.0] - 2026-09-18

### Correction: 400GBASE-FR4 is CWDM, not LAN-WDM
- Release 0.17.0 recorded, in `QDDSSMOBQE002CGP` and in its changelog entry, that "400GBASE-FR4 reaches the same 2 km over a duplex LC pair using four **LAN-WDM** wavelengths". **That is wrong.** 400GBASE-FR4 is on the CWDM grid.
- The conclusion was right for the wrong reason. The 4xFR1 part and a duplex FR4 part do not interoperate — but because one parallelises across eight fibres and the other multiplexes onto a pair, not because they sit on different grids. The module record is corrected and carries the correction in place; the 0.17.0 changelog entry is left as the dated record of what was said, and this entry is what corrects it.
- The error surfaced because GBC turns out to sell both parts at 2 km, and the FR4 one's product page states CWDM outright.

### A second new module, decoded but not recorded
- `QDDSSLOCQE002CGP` (GBC Photonics QSFP-DD FR4, CWDM, 1310 nm band, 2 km, LC duplex, 400GbE, EML + PIN) arrived as a product page with no datasheet. **No module record**, for the same reason as `QDDSSLOLOE010CGP` and `Q28SSLBBWE040CGP`: the schema requires a datasheet and none is held.
- Its compatibility list — Ciena `160-9600-900`, Cisco `QDD-400G-FR4-S`, Infinera `ZXS-QDF4ZZZZ-00`, Juniper `740-085349 (QDD-400G-FR4)`, Huawei as a generic port, and the native GBC coding — is held until the record can be written.

### Where the names confuse, the part numbers do not
- Two GBC parts at 2 km that no catalogue name separates: `QDDSSMOBQE002CGP` (`M` MPO, `OB` one wavelength, parallel, sold as 4xFR1) and `QDDSSLOCQE002CGP` (`L` LC, `OC` CWDM, multiplexed, sold as FR4). Same band, same reach, same modulation, not interoperable. **The part numbers differ in exactly the two fields that decide it — positions 6 and 8, connector and wavelength plan.**
- The same family also shows the scheme outperforming the marketing: `QDDSSLOCQE002CGP` and `QDDSSLOCQE010CGP` differ only in the distance field and both carry `OC`, CWDM. The 2 km part is sold as FR4, which is a CWDM PMD and so correct; the 10 km part is sold as LR4, which is not. One name is right, one is wrong, and the `OC` in both says so regardless.

### Still empty
- Seven registers, of 25 modules. Three datasheets outstanding: `Q28SSLBBWE040CGP`, `QDDSSLOLOE010CGP`, `QDDSSLOCQE002CGP`.

## [0.34.0] - 2026-09-18

### A new module, decoded but not recorded
- `QDDSSLOLOE010CGP` (GBC Photonics QSFP-DD LR8, 1310 nm, 10 km, LC duplex, 400GbE, EML) arrived as a product page with no datasheet. **No module record is written**, because `module.schema.json` requires a datasheet source, revision and retrieval date and none is held. The same rule kept `Q28SSLBBWE040CGP` out in release 0.23.0.
- Its compatibility list — Juniper `740-082823 (QDD-400G-LR)` and UfiSpace as a generic 400G QSFP-DD port — is held rather than published, since the validator requires the module record first.
- Constructing the datasheet URL was attempted. The file name slug follows the pattern the other QSFP-DD parts use and is derivable; the three numeric identifiers in it are not, and probing plausible values did not resolve. **Send the datasheet and the record and its register follow together.**

### The eight-laser code is in use
- The transmission method list has carried `0` for eight lasers since the scheme was first transcribed in release 0.9.0, and nothing in this catalogue used it. This part does: `QDD | S | S | L | OL | O | E | 010 | C | GP` reads as single rate, single mode, LC, LAN-WDM, **eight lasers**, EML, 10 km, commercial.
- Eight LAN-WDM lanes on a duplex pair carrying 400G over 10 km is 400GBASE-LR8, and the product title says LR8. The scheme identified the interface from the part number alone, before any datasheet for it existed here. Recorded in the reference file so the code is not left marked unused.

### Noted for when the record is written
- The product page omits the receiver row entirely, as the 100G-LR1 page does. The Juniper cross-reference reads `QDD-400G-LR` with no `8` and no reach suffix, where the 400G LR4-10 module in this dataset carries `740-096176 (QDD-400G-LR4-10)`. Both will need care.

### Still empty
- Seven registers, of 25 modules.

## [0.33.0] - 2026-09-18

### Added
- Coding register for `Q28SSL105E025CGP`, channel 105 of the O-band xWDM family: 6 rows from the product page list read 2026-09-18, all host rows `untested`, native GBC row carrying this channel's own part number.
- The list is identical vendor for vendor to channel 91's, which suggests the eight channels share one list. Six of the eight pages remain unread, so it is a suggestion and not a conclusion.

### The grid mislabel, now caught being wrong rather than lucky
- Release 0.31.0 recorded that the channel 91 page says "Lan-WDM" and noted the label held there **only by coincidence**: 91 ch sits on a LAN-WDM lane, but four of the eight channels do not. The prediction was that the same row would appear unchanged on a channel where it is false.
- The channel 105 page carries exactly that row. At **1311.43 nm this channel is 2.29 nm from the nearest LAN-WDM lane at 1309.14 nm** — a different channel, not a rounding of one. Pairing this module with a LAN-WDM multiplexer on the strength of that row means pairing it with the wrong passband.
- So the label is not a loose description that happens to fit some channels; it is printed unchanged on a channel where it is plainly wrong. Both records now say so, and the channel 91 note records the confirmation.
- The wavelength row again carries no figure, reading "Lan-WDM nm" where the product title on the same page gives 1311.43 nm.

### Still empty
- Seven registers, of 25 modules.

## [0.32.0] - 2026-09-18

### Added
- Coding register for `Q28SSLOLQL080CGP`, the 80 km ZR4: 2 rows from the product page list read 2026-09-18 — Cisco as a generic 100G QSFP28 port, and the native GBC coding carrying the module's own part number. No OEM class file follows; there is no OEM part number to put in one.

### The page prints this module's part number two different ways
- The product code field and the datasheet both read `Q28SSLOLQL080CGP`. The key features line on the same page reads `Q28SSLOLQE080CGP`. The difference is at **position 10 and nowhere else** — the laser field.
- That is precisely the position release 0.19.0 flagged as not fitting this module: the scheme reads `L` as DFB/DML low power, this transmitter is an EML, and there is no code for a low-power EML. **The vendor's own page hesitating between the two letters in exactly that field is the best evidence yet that it is being made to carry more than it can.** Recorded in the reference file alongside the original finding.
- Practical effect: a part number copied from the features line is a different sixteen-character code. Order against the product code.

### Where the SOA sits, half-answered
- Release 0.19.0 left it open: the datasheet names one amplifier in "EML+PIN SOA" without saying which side, and both sides showed evidence. The page gives the receiver as **"PIN+SOA"**, placing it on the receive path as a pre-amplifier — the vendor's own parsing of its own string, and consistent with a PIN reaching -28 dBm average per lane.
- The transmit side stays open. The page names one amplifier and puts it on the receiver, while 2.0 to 6.5 dBm per lane after a four-lane multiplexer is still more than an EML gives alone. `optical_amplifier_placement` is set to `receiver`, labelled as page-sourced.

### Also on this page
- The wavelength row reads "Lan-WDM nm" with no figure, as on the O-band channel page. The transmission method row does better, reading "4x LAN-WDM", which is correct. Module type, transmission type, modulation, reach and temperature all match the datasheet.

### Still empty
- Eight registers, of 25 modules.

## [0.31.0] - 2026-09-18

### Added
- Coding register for `Q28SSL091E025CGP`, channel 91 of the O-band xWDM family: 6 rows from the product page list read 2026-09-18, all host rows `untested`. Only the native GBC row carries a part number, and unusually it carries the module's own — most recent lists in this dataset leave that row as N/A. The other seven channels' registers stay empty; their pages have not been read and it is not known whether their lists match.

### A gap in the datasheet filled by the vendor's own page
- The datasheet names no detector for this family. The channel 91 page says **APD**, which is consistent with everything the datasheet does say — a 25 km O-band link with integrated FEC and an average-power sensitivity of -15 dBm. `receiver` moves from null to APD on all eight channel records, labelled as coming from the product page rather than the datasheet, and applied family-wide because a detector type is not channel-specific.
- Unlike the coherent module, where the page's APD claim contradicts the architecture its own datasheet describes, nothing here argues against it. The two claims are recorded differently for that reason.

### The grid label is right by accident on this channel and wrong on half the family
- The page's wavelength row reads "Lan-WDM nm" — **no figure at all**, where the product title on the same page gives 1304.58 nm.
- The grid label is also wrong for the family. Channel 91 does sit on a LAN-WDM lane, so the label happens to hold here, but only four of the eight channels do. Channels 75, 85, 95 and 105 fall midway between LAN-WDM lanes at 1297.80, 1302.31, 1306.85 and 1311.43 nm. The datasheet is precise — O-band xWDM at 200 GHz spacing, *aligned to* the 800 GHz LAN-WDM grid — and aligned to a grid is not the same as being on it.
- A buyer matching this module to a LAN-WDM multiplexer on the strength of that row would be right on four channels and wrong on four.

### Still empty
- Nine registers, of 25 modules.

## [0.30.0] - 2026-09-18

### A twelve-fibre module described as Duplex, on both parallel-optics pages
- The page for `QDDSSMOBQE002CGP`, read 2026-09-18, gives module type and transmission type as "Duplex". A duplex link is two fibres; this module puts four lanes on four fibre pairs of an MPO-12, and **the same page says MPO one row further down**, so it contradicts itself.
- The page for the 500 m sibling `QDDSSMOBQE0-5CGP`, read 2026-09-17, says the same. Both records now carry the conflict.
- This is the mirror image of the BiDi fault: there, single-fibre modules were called Duplex; here, twelve-fibre modules are. The cabling consequence is worse in this direction — someone ordering duplex LC cords against this row has bought the wrong connector type, not merely one cord too many.
- The transmit wavelength on both pages, 1310 nm against a table typical of 1311 nm, is rounding inside the stated window and is recorded as **not** an error, so the two do not get fixed together.

### Compatibility section read and empty, which is not the same as an empty list
- The page's compatibility heading appeared with no entries under it. Whether the vendor advertises no coding for this part or the reading was simply incomplete is not established, so the register stays empty and its type stays `none-supplied` rather than `vendor-published-list`.
- Worth resolving: the 500 m sibling has six codings from the register snapshot, and two parts one character apart in the distance field having entirely different coding coverage would itself be a finding.

### Still empty
- Ten registers, of 25 modules — unchanged, because this one could not honestly be filled.

## [0.29.0] - 2026-09-18

### Added
- Coding register for `QDDSSL75TEDSHCGP`, the coherent 400ZR: **one row**, Cisco `QDD-400G-ZR-S`, `untested`. The shortest list in this dataset against its most expensive module, and the third register here with no GBC Photonics native row.
- `data/oem-modules/400zr-qsfp-dd.json`: 1 OEM part number.

### A second impossible component on the same part
- The page gives the receiver as **APD**. A coherent receiver mixes the incoming signal with a local oscillator and takes its gain from that mixing, on balanced photodiodes; an avalanche photodiode supplies gain of its own at the cost of excess noise, which is what coherent detection exists to avoid needing. It does not fit the architecture the datasheet describes — the same optical table that specifies an LO acquisition range, I-Q amplitude imbalance and X/Y polarisation power difference.
- This is the second impossible component claim on this module, after the EML that its own part description and part number both assert for a transmitter that must be a tunable laser with an I-Q modulator. Recorded as printed and not adopted; `receiver` stays "coherent, with local oscillator".

### 120 km against 80 km, and both are true statements
- The page gives the reach as 120 km, the datasheet as a minimum target of 80 km on an amplified, noise-limited link. Neither is simply wrong: **120 km is the reach class named by the part number** — the distance field reads `DSH`, which the manufacturer's own scheme glosses as DCO Short Haul (120 km) — while 80 km is the figure with a specification behind it.
- The record keeps 80 km and notes 120 km as a class label. Anyone planning a span should read 120 km as a category rather than a budget: this module has 2 dB of passive loss budget and buys its reach with amplifiers and OSNR.

### Still empty
- Ten registers, of 25 modules.

## [0.28.0] - 2026-09-18

### Added
- Coding register for `Q28SSLOLQE020CGP`, the 20 km eLR4: 11 host-vendor rows plus the native GBC coding, from the product page list read 2026-09-18, all host rows `untested`.
- `data/oem-modules/100g-elr4-20km-qsfp28.json`: 2 OEM part numbers, both marked **variant**.
- **Raisecom** is new to the dataset — carrier access and transport equipment.

### The same OEM identity on two different modules
- The only two part numbers on this list, Huawei `02311KNU` and `02312BSS`, are the same numbers the 10 km `Q28SSLOLQE010CGP` carries in its snapshot-backed register, as `compatible` at rows 39203 and 39206. Huawei's own parts are 10 km LR4 parts.
- So the relation here is `variant`, not `equivalent`: the substitution goes one way. This module can stand in for the OEM part with margin to spare; the OEM part cannot stand in for this one on a 20 km span. The LR4 class file keeps the same two numbers as `equivalent`, where the reaches genuinely match.
- The operational consequence is recorded as `oem_identity_note`: **a module coded as either number announces itself as a 10 km part whichever GBC module it is.** Identity, inventory and DDM read alike from the switch, and nothing the host can see distinguishes an 11.6 dB link budget from a 7.3 dB one. The extra reach is real and invisible — it belongs in the fibre plant records, not in the switch.

### A clean product page, said so explicitly
- Every field on this page matches the datasheet: Duplex, LAN-WDM with all four lane centres spelled out, NRZ, EML and PIN, 20 km, 0 to 70 C. Worth recording, because the five BiDi pages read the same day carry between one and three errors each. These pages are not uniformly unreliable; the two families are maintained differently, and a reader should not discount the good ones.

### Still empty
- Eleven registers, of 25 modules.

## [0.27.0] - 2026-09-18

### Added
- Coding register for `Q28SSLBBWE010CGP`, the 10 km BiDi B-side: 4 rows from the product page list read 2026-09-18, all host rows `untested`, none carrying a part number. **Both BiDi pairs in this dataset are now complete**, records and registers on all four halves.

### This pair's halves match; the other pair's do not
- The 10 km A-side and B-side carry the same list vendor for vendor — Arista, Cisco, Huawei and a native GBC row on each. For a BiDi part that is what you want: a link needs one module of each side, so only the coding both halves have is usable, and here the intersection is the whole list.
- The 20 km pair does not match: its A-side names Arista and a native GBC row that its B-side does not. With the 10 km pair as a control, matching lists are evidently what these pages look like when both are maintained together, so the 20 km divergence is more likely a gap in one page than a real difference in coding. The lists still do not say, so the advice on those records stands — order to the intersection and ask the manufacturer.

### The temperature splice is on both halves
- The B-side page gives -5 to 70 C, the same splice as the A-side: low end from the absolute maximum, high end from the recommended range. Five BiDi pages have now been read and the operating temperature row is right on one of them.

### Not an error, again
- Transmit wavelength 1330 nm against an optical table value of 1331 nm. Rounding, as on the A-side: 1330 nm is what this module's own datasheet prints in its part description. Recorded so the 10 km pages are not swept into the 20 km wavelength correction, which is a genuine error.

### Still empty
- Twelve registers, of 25 modules.

## [0.26.0] - 2026-09-18

### Added
- Coding register for `Q28SSLABWE010CGP`, the 10 km BiDi A-side: 4 rows from the product page list read 2026-09-18, all host rows `untested`, none carrying a part number.

### A third way to get the temperature wrong
- The page gives the operating case temperature as **-5 to 70 C**. That is neither of the datasheet's two ranges: it takes the low end from the absolute maximum (-5 C) and the high end from the recommended operating range (70 C). This datasheet, v.221006.01E, is the only GBC document in this dataset that separates a survival range from an operating one, and the page undoes the separation. A buyer reading it would believe the module is specified to operate at -5 C, where the datasheet only promises it survives there.
- With four BiDi pages now read on the same day, the temperature row is right once and wrong three times, each differently: the 40 km page gives 0 to 70 C and matches its datasheet; this page splices two ranges; both 20 km pages give -5 to 75 C, which is **this** module's absolute maximum applied to modules whose own datasheets contain no such figure. Whoever maintains these rows is reading the wrong document, or the wrong row of the right one. Recorded as `product_page_family_note`.

### Not an error, and said so
- The page gives the transmit wavelength as 1270 nm against an optical table value of 1271 nm. Unlike the 20 km pages, this is not a different wavelength: 1270 nm is what this module's own datasheet prints in its part description, and both figures sit in the same lane window. Rounding. Recorded explicitly so the two cases are not conflated when the BiDi pages are reviewed together — the 20 km wavelengths need fixing, this one does not.

### Still empty
- Thirteen registers, of 25 modules. The 10 km B-side list has not been read, so no pair coverage comparison is possible for this pair yet — unlike the 20 km pair, where the two halves turned out to be listed against different hosts.

## [0.25.0] - 2026-09-18

### Added
- Coding register for `Q28SSLBBWE020CGP`, the 20 km BiDi B-side: 4 rows from the product page list read 2026-09-18, all `untested`, none carrying a part number, and no GBC Photonics native row — the second register here without one. The 20 km BiDi pair is now complete in the dataset, records and registers both.

### The two halves of one pair are listed against different hosts
- The A-side names Arista, Cisco, Dell, Extreme, Huawei and a native GBC row. The B-side names Cisco, Dell, Extreme and Huawei. **A BiDi link needs one module of each side, so the coding that counts is the coding both halves have** — and on the published evidence an Arista-coded pair cannot be completed, because only one half of it is listed as coded.
- Absence from a list is not proof a coding does not exist; the lists simply do not say. But a buyer working from them should order against the intersection — Cisco, Dell, Extreme, Huawei — and ask about Arista before committing. Neither page carries this comparison. It is visible only with both halves in one dataset, which is what this dataset is for.
- Recorded as `pair_coverage_note` on both records.

### The page revision reached both halves, identically
- Release 0.24.0 asked whether the revision seen on the A-side page had reached the B-side. It had, on the same day and in the same three ways: module type and transmission type corrected from "Duplex" to "BiDi (WDM)" and "Simplex"; operating case temperature changed from a correct 0 to 70 C to an incorrect **-5 to 75 C**; transmit wavelength left at 1310 nm against a datasheet 1331 nm.
- Two fixes, one regression and the link-stopping error untouched — on both halves, in one edit. Whoever revised these pages had them open together and did not reach the wavelength row.

### Still empty
- Fourteen registers, of 25 modules.

## [0.24.0] - 2026-09-18

### Added
- Coding register for `Q28SSLABWE020CGP`, the 20 km BiDi A-side: 6 rows from the product page list read 2026-09-18, all host rows `untested`. **Not one entry carries a part number**, the GBC Photonics row included — the thinnest list in this dataset. No OEM class file follows, because there is nothing to put in one.
- `product_page_conflict` may now be a list. This module needs two.

### The product page was revised, and it went both ways
- The page text for this module has been read twice, on 2026-09-17 and 2026-09-18, and changed between the readings.
- **Fixed:** module type and transmission type, which said "Duplex" and "Duplex" for a single-fibre BiDi part, now read "BiDi (WDM)" and "Simplex".
- **Introduced:** operating case temperature moved from a correct 0 to 70 C to **-5 to 75 C**. Datasheet v.240426.02L gives 0 to 70 C and states no -5/75 figure anywhere. That pair does exist in this dataset — in the 10 km BiDi datasheet, where it is the *absolute maximum* operating case range, a survival limit. The page has either taken a figure from another document or promoted a survival range to an operating specification; either way it now overstates the usable range by 5 C at each end.
- **Untouched:** transmit wavelength, still 1290 nm against a datasheet 1271 nm. Two errors fixed, one introduced, and the one that stops a link from coming up left alone.
- `Q28SSLBBWE020CGP` carries a note that its own page has not been re-read since 2026-09-17, so it is not known whether the same revision reached it.

### Still empty
- Fifteen registers, of 25 modules.

## [0.23.0] - 2026-09-18

### Confirmed, not added
- `Q28SSLBBWE040CGP` exists. It was derived from the part number scheme in release 0.11.0, by substituting `BB` for `AB`, before any B-side document was held here. Its product page, read 2026-09-18, gives a transmit wavelength of 1305 nm — the A-side's receive centre of 1304.58 nm, rounded — so the pair mirrors as expected.
- Juniper numbers its halves in step: the A-side carries `740-173676 (QSFP-100G-ERBD-U)`, the B-side `740-173677 (QSFP-100G-ERBD-D)`. Consecutive catalogue numbers, opposite suffixes. The `-U`/`-D` reading guessed at in 0.22.0 is now visible from both ends, though neither vendor says what the letters abbreviate.
- The A/B substitution in the part number scheme has now been tested twice and held both times, on the 20 km and 40 km pairs.

### Not added, and why
- **No module record for `Q28SSLBBWE040CGP`.** `module.schema.json` requires a datasheet with a source, a revision and a retrieval date, and the B-side datasheet is not held here. The A-side document, v.240802.01L, names only the A-side part number, so citing it for this one would put parameters under a part number whose datasheet has not been read. The 10 km BiDi pair was different: one document named both sides, which is why both were recorded in 0.14.0.
- Constructing the B-side datasheet URL was attempted, the way the O-band family's eight were recovered in 0.19.1. It did not resolve — the A-side file name embeds the part number and the wavelength, and the B-side slug is not derivable from it. **Send the B-side datasheet and the record follows, with its coding register held ready.**

### Held, not published
- The B-side compatibility list — Arista, Dell, Huawei, Nokia as generic 100G QSFP28 ports and the Juniper `-D` part — is not written to `data/compatibility/` because the validator requires the module record to exist first. It will go in with the record.

### Still empty
- Sixteen registers, of 25 modules.

## [0.22.0] - 2026-09-18

### Added
- Coding register for `Q28SSLABWE040CGP`, the 40 km BiDi A-side: 5 host-vendor rows from the product page list read 2026-09-18, all `untested`.
- `data/oem-modules/100g-er1-40-bidi-qsfp28.json`: 1 OEM part number.

### First register with no native GBC row
- Every other list in this dataset names GBC Photonics, with a part number or as N/A. This one does not. Whether that means no native coding is offered for the part or simply that the row was omitted, the list does not say, and the register says so rather than filling the gap.

### An OEM part number that carries a side
- Juniper `740-173676 (QSFP-100G-ERBD-U)` is the only part number on the list. ERBD reads as extended-reach BiDi and the `-U` suffix marks one half of a pair — the same way this module is one half of a pair. It is listed against the A-side, so the matching Juniper part for the B-side `Q28SSLBBWE040CGP` is presumably the other suffix. What `U` stands for is not stated and is not assumed; the record says to confirm the convention before ordering a pair. This is the first cross-vendor sign in this dataset that another manufacturer splits its BiDi catalogue the same way.

### The simplex reading is now the vendor's too
- Release 0.11.0 recorded the connector as simplex LC by inference: the datasheet says only "LC", and a BiDi module works on one fibre by definition. The product page, not held at the time, states it outright — module type "BiDi (WDM)", transmission type "Simplex".

### Which makes the 20 km pages worse
- The pages for `Q28SSLABWE020CGP` and `Q28SSLBBWE020CGP` give module type "Duplex" and transmission type "Duplex" for parts that are BiDi on one fibre. The 40 km page proves the vendor can describe these correctly. Each 20 km page now carries two independent errors about the same module: the transmit wavelength, recorded in `product_page_conflict` since release 0.12.0, and this. Both records say so.

### Still empty
- Sixteen registers, of 25 modules.

## [0.21.0] - 2026-09-18

### Added
- Coding register for `Q28DSLOLQE010CGP`, the dual-rate LR4/OTU4 part: 12 host-vendor rows plus the native GBC coding, from the product page list read 2026-09-18. All host rows `untested`.
- `data/oem-modules/100gbase-lr4-otu4-qsfp28.json`: 8 OEM part numbers.
- **PacketLight** is new to the dataset, and it fits the module: PacketLight makes optical transport equipment, and this is the part that carries OTU4 — a transport rate rather than an Ethernet one. Huawei's entry here is `OSN010N24`, from the OptiX OSN transport line rather than a switch, where the single-rate sibling's register lists four ordinary Huawei switch optics instead. The dual-rate part's compatibility list leans towards transport platforms in a way the single-rate one does not.

### The same Juniper part, written two ways
- This list gives `740-073859 (QSFP-100G-LR4-D)`. The single-rate module's register gives `QSFP-100G-LR4-D (740-073859)` — the same two identifiers in the opposite order. Each list is transcribed as printed, per the rule this dataset works by, so the two spellings stand as they are. They do not match automatically: the validator keys a register row on whatever precedes the bracket, so one indexes as `740-073859` and the other as `QSFP-100G-LR4-D`. Recorded on both records and in both OEM class files, because a query across the two registers will otherwise miss it.

### Two OEM class files for one PMD, on purpose
- `100gbase-lr4-otu4-qsfp28.json` overlaps `100gbase-lr4-qsfp28.json` by PMD and exists separately because the two modules' registers rest on different evidence: a coding register snapshot for the single-rate part, where four shared rows are `compatible`, and a product page list for the dual-rate part, where everything is `untested`. The files cross-reference each other and say so. The difference in status is the finding, not a defect to normalise away.

### Confirmed by the product page
- Transmission method "Lan-WDM [1295.56, 1300.05, 1304.58, 1309.14 nm]" and throughput "100 GbE; OTU4", both matching the record written from the datasheet in release 0.10.0.

### Still empty
- Seventeen registers, of 25 modules.

## [0.20.0] - 2026-09-18

### Added
- Coding register for `QDDSSLOCQE010CGP`, the first of the empty registers to be filled: 8 host-vendor rows plus the native GBC coding, from the product page compatibility list read 2026-09-18. All host rows `untested` — a published list is not a register snapshot and not a test.
- `data/oem-modules/400g-lr4-10-qsfp-dd.json`: 3 OEM part numbers. Ciena, Cisco, Huawei, UfiSpace and Viavi appear in the register with no part number of their own.
- **Viavi** is the first test and measurement manufacturer in any register here. Every other vendor in this dataset's registers makes switches or routers; a coding for Viavi means the module can be driven by field test gear.

### The CWDM finding confirmed a third time
- Release 0.9.0 recorded that this module is named LR4 while its optics are CWDM, on the evidence of the datasheet's lane windows and the `OC` bandwidth code in the part number. The product page, not held at the time, states it outright: transmit wavelength 1270/1290/1310/1330 nm, transmission method "CWDM [1270, 1290, 1310, 1330 nm]". Three independent sources now agree against the name.

### Two reporting errors in the generated pages, fixed
- `host_models_note` was hardcoded to "100GBASE-X QSFP28 ports" in all three languages and appeared on every module page, including the four QSFP-DD ones — telling a reader that the listed hosts have QSFP28 ports when the page had correctly filtered them to QSFP-DD. The filtering was right; only the sentence was wrong. It now takes the port type from the host files themselves, `100gbase-x-qsfp28` or `400gbase-x-qsfpdd`.
- The host table on `compatibility-matrix.md` had a five-column header — Host vendor, Form factor, Models, Ports, Test records — and four-cell rows. Every number sat one column to the left of its heading, so model counts read as form factors. The missing cell is now filled from `form_factors`.
- Both defects entered in 0.8.0, when hosts were generalised beyond one port type. Nothing in the data was wrong; the pages described it wrongly.

### Still empty
- Eighteen registers, of 25 modules.

## [0.19.2] - 2026-09-18

### Fixed — found by auditing this dataset against its own earlier releases
- `QDDSSMOBQE0-5CGP` had no `fec_required` field and no mention of FEC at all, while every other PAM4 module here carries one with its basis written out. Added, true, on the same footing as the rest: the datasheet states no requirement in words but specifies stressed sensitivity against the BER of IEEE Std 802.3bs clause 124.1.1, a pre-FEC reference.
- `QDDSSMOBQE002CGP` claimed its FEC reasoning was "the same reasoning as the 500 m sibling". The sibling carried no such reasoning, so the cross-reference pointed at nothing. It now names the clause each datasheet actually cites — 802.3bs 124.1.1 there against 802.3cd 140.1.1 here.

### Known and not fixed
- `Q28SSLOLQE010CGP` still has no `fec_required`. That record predates this work and carries a `reviewed_by` attribution. Its own datasheet, v.221114.01H, is not held here; the dual-rate sibling's document has a numerically identical 100GBASE-LR4 table stating BER 1E-12 without FEC, which would make the answer false, but that is an inference across two documents onto a reviewed record and is left for its owner.
- Field names for the same physical quantity differ across records — five spellings for transmit OMA, seven for receiver sensitivity, four for the damage threshold. Each record follows the wording of its own datasheet, which is deliberate and keeps transcription honest, but it makes querying across records by hand-matching rather than by key. Left as is pending a decision on whether to add normalised aliases alongside the as-printed names.
- Coding registers and OEM cross-reference files exist only for the first six modules. That follows the input: those six arrived with compatibility lists, the other nineteen did not.

## [0.19.1] - 2026-09-18

### Fixed
- Each of the eight O-band xWDM channel records now cites the datasheet copy linked from its own product page. All eight were citing the 91 ch copy, because that was the page which reached this dataset first.
- Salumanus hosts the one document eight times, once per channel page. All eight copies verified byte-identical on 2026-09-18: 309689 bytes, SHA-256 `b769cb05251d8e90…`. The source note on each record says so, so a reader comparing two URLs does not go looking for a difference that is not there.
- Six of the eight URLs were derived from the two that were known — the numeric identifiers advance by one per channel in catalogue order, with a constant offset of 19382 between the two numbers — and the remaining two were found by search: the first two channels carry `-100000-` where the rest carry `-100001-`. Every one was fetched and checked rather than assumed.

### Not changed
- No parameter moved. `Q28SSL105E025CGP`, the channel this release was prompted by, was already recorded in 0.18.0 together with the other seven; its datasheet is the same document under a different URL.

## [0.19.0] - 2026-09-18

### Added
- Module `Q28SSLOLQL080CGP` (GBC Photonics QSFP28 100G-ZR4, LAN-WDM, EML + PIN with an SOA, LC duplex, 80 km) from datasheet v.240128.01H. Twenty-fifth module, longest reach in the dataset, and the first with an optical amplifier.
- Module records may carry `optical_amplifier`; `tools/build_docs.py` renders it as its own row.

### The largest budget here, and where it comes from
- **30 dB** in average power, against 18.5 dB for the 40 km BiDi part with an APD and 11.6 dB for the 20 km eLR4. Eight times the reach of the 10 km LR4 for 0.5 W more, on the same wavelength plan and the same 38-pin interface. Both ends of the optics pay for it: the transmitter launches 6.3 dB harder per lane at its minimum, 2.0 dBm against -4.3 dBm, and the receiver hears 17.4 dB deeper, -28 dBm against -10.6 dBm. The third part of the trade is FEC — this module is specified at BER 5E-5 with it, where the 10 km and 20 km LAN-WDM parts are error-free at 1E-12 without.
- Per-lane and total launch powers are consistent for four lanes: 2.0 dBm per lane gives 8.02 dBm against a stated 8.0, and 6.5 dBm gives 12.52 against 12.5.

### Attenuate before connecting two of these
- Maximum receive power is -7 dBm and minimum launch is 2.0 dBm, so a direct link needs **9.0 dB of attenuation to work, 13.5 dB at maximum launch**. And the maximum launch power of 6.5 dBm per lane is exactly the receiver damage threshold of 6.5 dBm — a short link at the top of the launch window sits on the damage limit with no margin. Recorded in `derived.back_to_back_attenuation_db` as a warning, the second such in this dataset after the O-band xWDM family.

### Where the SOA sits is not stated
- The part description reads "EML+PIN SOA" and names one amplifier without saying which side it is on. Both sides show evidence: a PIN reaching -28 dBm average per lane at 25.78 Gb/s is far beyond an unamplified PIN, and 2.0 to 6.5 dBm per lane after a four-lane multiplexer is above what an EML gives alone. The datasheet settles neither and names no second amplifier. Recorded as an open question rather than resolved.

### The laser field says DFB/DML for an EML
- Position 10 carries `L`, which the scheme reads as DFB/DML low power, while the description says EML and the low power in question is 4.5 W of electrical consumption. The legend pairs laser type with a power class and has no code for a low-power EML. This is the second laser-field mismatch in the dataset after `QDDSSL75TEDSHCGP`, whose `E` claims an EML for a coherent transmitter that cannot be one. The reference file now marks both and says the laser field is the one position in the scheme not to trust without the datasheet.

### Recorded from the datasheet rather than resolved
- The applications line calls this "100GBASE-ZR4". IEEE defines no such PMD; ZR4 is an industry designation with no clause and no MSA behind it. `standard` is `100G-ZR4` and `ieee` is null.
- The receiver block heads its wavelength rows "Transmit wavelengths"; the difference in launch power between lanes is given in dBm for what is a ratio; the transmitter data rate row carries an "At 1 MHz" remark belonging to a voltage measurement; the absolute maximum supply voltage is printed "-0,5" with a decimal comma and carries a "Non-condensing" remark that belongs to the humidity row.
- On the credit side, the damage threshold is 6.5 dBm in both tables. Three other GBC datasheets here contradict themselves on exactly that figure; this one does not.
- Unique to this datasheet: a 5 % transmitter eye mask margin, and a receiver 3 dB electrical upper cutoff frequency of 31 GHz.

### Empty coding register, published as such
- Nineteen registers now stand empty, of 25 modules.

## [0.18.0] - 2026-09-17

### Added
- Eight modules, `Q28SSL071E025CGP` through `Q28SSL105E025CGP` (GBC Photonics QSFP28 O-band xWDM, single wavelength PAM4, LC duplex, 25 km) from datasheet v.220519.01A. One document covers the whole family, names all eight part numbers with their channels in an ordering table, and gives one set of parameters for all of them. Seventeenth to twenty-fourth modules; the dataset now holds 24.
- Module records may carry `wdm_channel` and `wdm_family`; `tools/build_docs.py` renders a WDM channel row.

### The receiver damage threshold is below the transmitter output
- Damage threshold **-2.4 dBm**, against a launch power of 0 to 5.6 dBm from this same module. **Two of these connected with a short patch cord destroy the receiver.** A back-to-back or short-span link needs at least 2.4 dB of attenuation to survive and 3.0 dB to work, rising to 8.0 and 8.6 dB against the maximum launch. Every other module in this dataset has a damage threshold between +3 and +5.5 dBm and tolerates its own output directly. Recorded in `derived.back_to_back_attenuation_db`, labelled a warning rather than a budget.

### FEC inside the module, for the first time here
- "PAM4 optical signal with integrated FEC", and note 4 specifies the receiver against a post-FEC BER below 1E-15. Every other PAM4 module in this dataset is specified at a pre-FEC error rate and leans on the host PCS. Here the host sees a plain 4x25.78 Gb/s CAUI-4 interface and configures no FEC at all, so `fec_required` is false — for the opposite reason to the NRZ modules, which do not need it.

### Sold per channel
- Eight part numbers differing only in the channel. Four of them — 71, 81, 91 and 101 — sit exactly on the LAN-WDM lanes the LR4 modules in this dataset use; the other four fall midway between. The catalogue channels are 400 GHz apart, computed from the stated wavelengths, where the datasheet describes a 200 GHz grid aligned to the 800 GHz LAN-WDM grid: every second channel of that grid is offered.
- The transmitter is fixed to its channel; the receiver is broadband, 1290 to 1325 nm, so it accepts any channel of the family. A link needs a matched pair at the same channel.

### The part number field widths are not fixed
- For these parts the bandwidth field runs **three** characters and absorbs the transmission-method position: `091` is channel 91 on the O-band grid, with no separate transmission code. The scheme's own bandwidth list says so — `0xx` for a channel on the 100 GHz grid, `xxx` on the 50 GHz or O-band grid — while its diagram draws a two-character box. Total length stays 16. Recorded in the reference file, which had assumed fixed widths since release 0.9.0.

### Recorded from the datasheet rather than resolved
- Receiver sensitivity is printed in the **Typical** column, not Maximum. A typical sensitivity is not a guaranteed limit, so the 15 dB budget derived from it is softer evidence than the same figure elsewhere here. Its symbol is printed RXOMA although the quantity is average power, and receiver overload is printed in the Minimum column for what is a limit.
- Damage threshold is -2 dBm in Absolute Maximum Ratings and -2.4 dBm in the optical table. Third GBC datasheet in this dataset to contradict itself on that one figure.
- The absolute maximum operating case temperature range, -5 to 75, is printed with the unit **V**. It is degrees Celsius.
- Extinction ratio minimum is 6 dB, against 3.5 to 4 dB everywhere else here.
- Only datasheet in this dataset to specify low-speed control signal levels, and the only one to cite laser safety with an edition year and the US regulation: IEC 60825-1:2014 and 21 CFR 1040.10.

### Empty coding registers, published as such
- Eighteen registers now stand empty, of 24 modules.

## [0.17.0] - 2026-09-17

### Added
- Module `QDDSSMOBQE002CGP` (GBC Photonics QSFP-DD 4xFR1, four parallel 100G-FR1 lanes at 1311 nm, MPO-12, 2 km) from datasheet v.210218.01E. Sixteenth module.

### Four times the reach for 0.7 dB
- The part number differs from the 500 m `QDDSSMOBQE0-5CGP` in the distance field alone, `002` against `0.5`. Of the seventeen optical figures the two datasheets share, four move: the transmitter launches 0.6 dB harder in OMA and 0.5 dB harder in average power, the receiver hears 0.1 dB deeper unstressed and 0.6 dB deeper stressed, and it accepts 0.5 dB more OMA at the top of its range. Budget goes 3.6 dB to **4.3 dB** and stressed margin 1.1 dB to 2.3 dB, at the same 10 W. Optical return loss tolerance moves the other way, 21.4 dB down to 17.1 dB.
- That makes a fourth family in this catalogue separated by the distance field alone, after LAN-WDM at 10 and 20 km, BiDi at 10 and 20 km, and now parallel O-band at 500 m and 2 km. In every case the field marks a better transmitter and a better receiver, not a relabelling.

### A naming trap, again
- "4xFR1" on an MPO-12 is four independent lanes on four fibres at one wavelength. **400GBASE-FR4 reaches the same 2 km over a duplex LC pair using four LAN-WDM wavelengths.** The two are not interoperable and share nothing but the reach and a syllable. Recorded in `standard_note`, the same class of trap as the 400G "LR4" that turned out to be CWDM in release 0.9.0.
- Breakout is genuinely available here, unlike on `QDDSSLOCQE010CGP`: parallel lanes on separate fibres can be fanned out to four peers, where wavelength-multiplexed lanes on one pair cannot.

### An orphan explained
- `QDDSSLOCQE010CGP` was recorded in release 0.9.0 with an orphaned note: it defines the Ceq coefficient from IEEE Std 802.3-2018 clause 121.8.5.3, but no row in its table uses it. This datasheet carries the same note **with the two rows it belongs to** — TDECQ minus 10log10(Ceq) and SECQ minus 10log10(Ceq), both capped at 3.4 dB. The rows were dropped from that document and the note was left behind. Both records now say so; the orphan is an editing loss, not a specification gap.

### Recorded from the datasheet rather than resolved
- Receiver damage threshold is 5 dBm in Absolute Maximum Ratings and 5.5 dBm in the optical table. Half a decibel apart in one document; the conservative figure applies. The 500 m sibling carries the same contradiction with a wider gap, 5.5 against 3.5 dBm.
- LOS hysteresis is printed with 0.5 in the Typical column and 5 in Maximum, where the sibling gives 0.5 dB as a minimum.
- Sensitivity is printed as a formula, `Max(-4.5, SECQ - 5.9)`, and note 7 marks it informative and defined for a transmitter with SECQ up to 3.4 dB — so the 4.3 dB budget is an upper bound on what is available, not design margin.

### Empty coding register, published as such
- Ten registers now stand empty. The codings of the 500 m sibling are deliberately not carried across despite the near-identical part number.

## [0.16.0] - 2026-09-17

### Added
- Module `QDDSSL75TEDSHCGP` (GBC Photonics QSFP-DD 400ZR, coherent DP-16QAM, DWDM tunable, DCO short haul) from datasheet v.210713.01H. Fifteenth module and the first coherent one: first tunable, first DWDM, first C-band, first specified by OSNR rather than by a bit error rate.
- Module records may carry `frequency_thz`, `channel_spacing_ghz` and `tunable`; `tools/build_docs.py` renders a Tuning row for them. The Lanes x rate row now falls back to baud rate and then to aggregate rate when no per-lane bit rate is given, instead of printing an empty figure.

### The loss budget is the wrong measure here, and the number says so
- Every other record in this dataset leads with a link budget in dB of optical loss. For this module that figure is **2.0 dB** — transmit power minimum -10 dBm against an input sensitivity of -12 dBm. Two decibels is less than a pair of connectors and a short patch, and it is not a defect: the datasheet gives the target reach as 80 km on an "Amplified Link - Noise limited". Reach is bought with amplifiers and spent on OSNR, not bought with launch power and spent on fibre loss. The record says this explicitly so the 2 dB is not read against the 11.6 dB of the eLR4 or the 18.5 dB of the 40 km BiDi part, which would be comparing two different physics.
- The figure that does set reach is stated directly: OSNR tolerance 26 dB in 0.1 nm. Also recorded: 2400 ps/nm of chromatic dispersion tolerance, 10 ps of PMD, 3.5 dB of PDL, 50 rad/ms of state-of-polarisation change. Converting the CD figure to a fibre length needs a dispersion coefficient the datasheet does not give, so no distance is derived from it.

### The laser field says EML, and it cannot be
- The part description and the part number both call the transmitter an EML. A 400ZR transmitter produces a dual-polarisation 16QAM constellation, which needs a tunable laser driving an I-Q modulator; an electro-absorption modulated laser modulates intensity only. The datasheet's own optical table settles it by specifying mean I-Q amplitude imbalance and the power difference between X and Y polarisations, neither of which exists in an EML link. Recorded as printed and flagged, not corrected.

### 16.5 W
- Against 10 W for the 400G direct-detect modules here and 2.5 to 4.5 W for the 100G parts. Coherent DSP, a tunable laser and an I-Q modulator are what the difference pays for, and a host cage and its thermal design have to be checked against the figure before the module is ordered. Supply voltage is also tighter than anything else here, 3.2 to 3.4 V against the usual 3.135 to 3.465 V.

### The part number scheme holds outside direct-detect
- This part is the first to exercise the DWDM tunable bandwidth codes, `T` for tunable transmission, and the ACO/DCO distance codes in place of a length. All three decode cleanly and agree with the datasheet. Two limits surface with them: the bandwidth field records one spacing, `75`, for a module that supports both 75 and 100 GHz, and the laser field carries the EML claim discussed above.
- Derived from the stated 191.3 to 196.1 THz range: 65 channels at 75 GHz spacing, 49 at 100 GHz. The datasheet gives the range and the spacings but no channel count.

### Empty coding register, published as such
- Nine registers now stand empty. Host support matters more than usual for this one: beyond accepting the coding, a host has to provision channel frequency, grid spacing and transmit power, and supply 16.5 W with the cooling for it.

## [0.15.0] - 2026-09-17

### Added
- Module `Q28SSLOLQE020CGP` (GBC Photonics QSFP28 100G-eLR4, LAN-WDM, EML + PIN, LC duplex, 20 km) from datasheet v.210414.01H. Fourteenth module, third member of the LAN-WDM family.

### Where the extra 10 km comes from
- Thirteen of the fifteen optical parameters this datasheet shares with `Q28SSLOLQE010CGP` are identical, down to the eye mask and the 2.2 dB TDP. Exactly two differ, and they are exactly the two that buy the distance: the transmitter launches 2.3 dB harder (OMA minimum 1.0 dBm against -1.3 dBm) and the receiver hears 2.0 dB deeper (-10.6 dBm against -8.6 dBm). Budget goes from 7.3 dB to **11.6 dB** at the same 4 W. A better transmitter and a better receiver in the same envelope, not a different design.
- And no FEC: sensitivity is specified at BER 10^-12 with PRBS31. Worth setting against `Q28SSLOBSE010CGP`, which reaches half as far on 6.8 dB and needs host FEC to do it. Four NRZ carriers on a LAN-WDM grid are still the cheaper way to buy optical margin; the single-lambda parts buy fewer lasers instead.

### No compliance claim, and that is correct
- The datasheet cites no standard at all, where the 10 km sibling and the dual-rate part both claim IEEE 802.3ba. eLR4 is an industry designation with no MSA or IEEE document behind it, and 20 km is outside what Clause 88 covers. `ieee` is null and `standard_note` says why. The optical table is nonetheless headed "100GBASE Operation", which is recorded as printed.

### Recorded from the datasheet rather than resolved
- The transmitter table has no "Launch power in OMA minus TDP" row, which both 10 km LAN-WDM datasheets carry at -2.3 dBm. With the same 2.2 dB TDP cap and the raised OMA minimum the equivalent figure would be -1.2 dBm, but the datasheet does not state it and none is recorded.
- A minimum link distance of 2 m is stated, as on `Q28DSLOLQE010CGP`. Most GBC datasheets here give no lower bound.
- The minimum average receive power equals the sensitivity exactly, -10.6 dBm — consistent, unlike the 40 km BiDi module where the stated minimum sits 2 dB below the sensitivity printed beside it.

### Empty coding register, published as such
- Eight registers now stand empty. The codings of `Q28SSLOLQE010CGP` are deliberately not carried across despite the shared wavelength plan: coding identifies a part number to a host, and these are two part numbers.

## [0.14.0] - 2026-09-17

### Added
- Modules `Q28SSLABWE010CGP` and `Q28SSLBBWE010CGP` (GBC Photonics QSFP28 100G-LR1, BiDi A-side and B-side, EML + PIN, 10 km) from datasheet v.221006.01E. Twelfth and thirteenth modules, and the second complete BiDi pair. One document covers both sides, names both part numbers in its ordering table and gives a wavelength row for each, so both are recorded from it rather than one being derived.

### The same optics as the duplex single-lambda module
- All fifteen optical parameters the two datasheets share are identical to `Q28SSLOBSE010CGP`: transmit OMA, average launch power, both OMA-minus-TDECQ limits, TDECQ, SMSR, extinction ratio, average receive power, receive OMA, sensitivity, reflectance and return loss tolerance. Both claim the same 100G Lambda MSA 100G-LR specification. The link budget is the same 6.8 dB over the same 10 km. What differs is the fibre: the duplex part uses two strands at 1310 nm, this pair uses one strand at 1271 and 1331 nm, and it costs 0.5 W more — 4.5 W against 4.0 W. A cabling argument, not a performance one.
- Where the two datasheets differ, this one is the more complete. It prints the sensitivity as a formula, `MAX(-6.1, SECQ - 7.5)`, where the duplex datasheet gives the bare -6.1 dBm; it supplies a stressed sensitivity of -4.1 dBm where that one gives none; and it separates an absolute maximum operating case temperature of -5 to +75 C from the recommended 0 to +70 C, which no other GBC datasheet here does. LOS thresholds differ between the two: -26/-12 and -10 dBm here against -30 and -15 dBm there. The optics are shared, the LOS circuit is not.

### Two BiDi families on one wavelength pair
- The 10 km and 20 km pairs both run 1271 nm against 1331 nm and their part numbers differ only in the distance field. They are built to different MSA specifications, carry different receiver thresholds and are coded separately, so the shared wavelengths are not a licence to mix them; the record says so and makes no interoperability claim. The 40 km pair is the one that differs optically, on LAN-WDM.

### Rounding, not error
- The datasheet part descriptions say 1270 nm and 1330 nm where the optical table gives 1271 and 1331. Both figures sit in the same lane window, so this is rounding inside one document — unlike the 20 km parts, whose product pages name wavelengths outside the window their own datasheet prints. The distinction is recorded on each module so the two cases are not confused.

### Stated, not inferred
- This datasheet says "BiDi LC receptacles" in as many words, where the 20 km and 40 km datasheets say only "LC" and those records carry the simplex reading as an inference. It is also the only GBC document here that cites a management specification with a revision, SFF-8636 Rev 2.10a.

### Empty coding register, published as such
- Seven registers now stand empty: all five BiDi parts, `QDDSSLOCQE010CGP` and `Q28DSLOLQE010CGP`.

## [0.13.0] - 2026-09-17

### Added
- Module `Q28SSLBBWE020CGP` (GBC Photonics QSFP28 100G-LR1-20, BiDi **B-side**, EML + PIN, simplex LC, 20 km) from datasheet v.240426.02L. Eleventh module, and the first complete BiDi pair in the dataset.
- `tools/validate.py` now checks BiDi pairs: when both sides are in `data/modules/`, their wavelengths must mirror, their sides must differ and their counterpart pointers must agree. Verified against a deliberate one-nanometre error, which the check catches.

### The predicted part number was right
- `Q28SSLBBWE020CGP` was derived in release 0.12.0 from the manufacturer's part number scheme by substituting `BB` for `AB`, before any B-side datasheet was in hand. The datasheet has now arrived and matches: this module transmits 1331 nm and receives 1271 nm, exactly the reverse of the A-side, on the same revision v.240426.02L. The A-side record's `counterpart_note` is updated from derived to confirmed. The 40 km pair's counterpart remains a derivation — no B-side datasheet for it yet.

### The same product-page error on both halves of the pair
- A-side page says 1290 nm against a datasheet 1271 nm. B-side page says 1310 nm against a datasheet 1331 nm. Both page figures fall outside the transmit window their own datasheet states.
- The two page figures are not random: 1290 and 1310 nm sit on CWDM lanes 2 and 3, while the datasheets use lanes 1 and 4. The pair on the pages is a plausible-looking CWDM pair and the wrong one, which is why the error survives a casual read. **Two modules ordered on the page figures would not link to each other or to anything else.**

### Recorded from the datasheet rather than resolved
- The receive power, overload and damage threshold rows are printed with an empty unit column here, where the A-side datasheet supplies dBm for the same three rows. Values are identical; the unit is carried over with a note.

### Empty coding register, published as such
- Five registers now stand empty: both 20 km BiDi parts, `Q28SSLABWE040CGP`, `QDDSSLOCQE010CGP` and `Q28DSLOLQE010CGP`.

## [0.12.0] - 2026-09-17

### Added
- Module `Q28SSLABWE020CGP` (GBC Photonics QSFP28 100G-LR1-20, BiDi A-side, EML + PIN, simplex LC, 20 km) from datasheet v.240426.02L. Tenth module, second BiDi.
- Module records may carry a `product_page_conflict` block; `tools/build_docs.py` renders it as a row naming both claims and which one the record follows.
- `reference/gbc-part-number-scheme.md`: tenth module decoded, and the limit of the `AB` code recorded — see below.

### The product page states the wrong transmit wavelength
- The Salumanus title for this code reads "BiDi TX: 1290nm". The datasheet says 1271 nm twice: in the part description, and as the typical of a transmit window running 1264.5 to 1277.5 nm. **1290 nm is outside that window**, so the two are not describing the same transmitter. The datasheet is followed and the conflict is recorded in the module file rather than silently resolved. The hosted PDF file name also carries 1290nm, so the error is upstream of the page copy.
- This is the most consequential product-page error in the dataset so far. A BiDi module bought on the wrong wavelength pair does not link at all, and the part number carries no wavelength, so there is no second chance to notice before it is in a cage.

### `AB` says which side, not which pair
- `Q28SSLABWE020CGP` and `Q28SSLABWE040CGP` carry the same `AB` code and differ only in the distance field, yet they are cut from different grids: this one uses CWDM 1271/1331 nm, 60 nm apart, the 40 km part uses LAN-WDM 1309.14/1304.58 nm, 4.56 nm apart. Two A-side modules of the same family do not link to each other and the part number gives no warning. Recorded in the reference file: read BiDi wavelengths off the datasheet, the scheme does not carry them.
- Both pairs are cut from grids this dataset already holds. 1271 and 1331 nm are exactly `Q28SSLOCQD002CGP`'s lane0 and lane3 centres, as 1309.14 and 1304.58 nm were `Q28SSLOLQE010CGP`'s lane3 and lane2.

### Recorded from the datasheet rather than resolved
- Extinction ratio is printed in dB here, correctly. The later 40 km datasheet v.240802.01L prints the same quantity as dBm, so that unit error was introduced in the newer revision rather than inherited.
- Receiver overload is printed in the Typical column; an overload threshold is a limit. Reach is printed in Typical too, where the 40 km datasheet uses Maximum.
- Absolute maximum supply voltage has a lower limit of 0 V where every other GBC document here says -0.5 V, and the data input voltage is printed "-0,3" with a decimal comma in a document that uses points elsewhere.
- Supply current and power dissipation sit under a heading "Transmitter Parameter" which the table then repeats for the transmitter's own rows. The transmitter table heading is spelled "Transmiter".
- The same Fibre Channel reference as the 40 km part backs the reach figure: "FC-PI-6 Rev. 3.1 and IEEE 802.3 standards, with FEC".

### Budget
- 10.4 dB OMA over 20 km with a PIN, against 18.5 dB over 40 km with an APD on the sibling. Doubling the reach costs 8.1 dB and the detector that supplies it; both draw 4.5 W.

### Empty coding register, published as such
- Four registers now stand empty: this module, `Q28SSLABWE040CGP`, `QDDSSLOCQE010CGP` and `Q28DSLOLQE010CGP`.

## [0.11.0] - 2026-09-17

### Added
- Module `Q28SSLABWE040CGP` (GBC Photonics QSFP28 100G-ER1-40, BiDi A-side, EML + APD, simplex LC) from datasheet v.240802.01L. Ninth module, and the first with an APD receiver, the first BiDi, the first single-fibre part and the longest reach in the dataset at 40 km.
- Module records may carry a `bidi` block; `tools/build_docs.py` renders side, both wavelengths and the counterpart part number as one row. Records without it are untouched.
- `reference/gbc-part-number-scheme.md`: ninth module decoded, a paragraph on BiDi sides, and a note that revision v.240802.01L sharpens two laser codes (`H` is EML high power, `L` is DFB/DML low power) and reads `W` as WDM (BiDi). Later revisions are the better authority where pages overlap.

### The side of a BiDi module is written in one place only
- A BiDi link needs one A-side and one B-side. This part is the A-side: it transmits on 1309.14 nm and listens on 1304.58 nm, so two of them facing each other pass no traffic. Neither the product title nor the datasheet body says which side it is — only positions 7-8 of the part number, `AB`. The scheme's `BB` implies `Q28SSLBBWE040CGP` for the other end, recorded as derived from the scheme and not confirmed against a catalogue.
- The two wavelengths are lanes 3 and 2 of the LAN-WDM grid already in this dataset: 1309.14 and 1304.58 nm are exactly `Q28SSLOLQE010CGP`'s lane3 and lane2 centres. The BiDi pair is cut from a grid another record already holds, so the values check against something other than their own datasheet.

### Connector recorded as simplex, which the datasheet does not say
- Datasheet and product title say only "LC". BiDi means one fibre by definition and the mechanical drawing shows a single ferrule, so the connector is a simplex LC. Recorded as such with the silence noted: duplex patch cords ordered for this module are one cord too many and will be connected wrongly.

### An APD, and what it costs
- 18.5 dB OMA budget against 7.3 dB for the 10 km LR4 and 6.8 dB for the 10 km LR1. Four times the distance needs more than four times the budget and the avalanche photodiode is what supplies it. The cost shows up in the power line: 4.5 W to move the same 100 Gb/s the LR4 moves on 4.0 W.

### Recorded from the datasheet rather than resolved
- The extinction ratio row prints its unit as dBm. Extinction ratio is a ratio and its unit is dB. Transcribed as dB with the error noted.
- The reach footnote bases distances on "FC-PI-6 Rev. 3.1 and IEEE 802.3 standards, with FEC". FC-PI-6 is a Fibre Channel physical interface document, an unexpected reference for a 100G Ethernet part.
- Minimum receive power is stated as -16.0 dBm while average-power sensitivity is -14.0 dBm. The datasheet does not reconcile the two; the lower figure is not a guaranteed operating point.
- Supply voltage is 3.13 to 3.47 V where every other GBC datasheet here says 3.135 to 3.465 V. Rounding, recorded as printed.
- Supply current and power dissipation sit in a table headed "Transmitter Parameter" although both are module-level figures.

### Empty coding register, published as such
- No compatibility list arrived and the module is absent from the 2026-07-03 snapshot. Three registers now stand empty: this module, `QDDSSLOCQE010CGP` and `Q28DSLOLQE010CGP`.

## [0.10.0] - 2026-09-17

### Added
- Module `Q28DSLOLQE010CGP` (GBC Photonics QSFP28, dual rate 100GBASE-LR4 and OTU4 4I1-9D1F, EML + PIN) from datasheet v.201029.02H. Eighth module, first dual-rate entry.
- Module records may carry `rates` and `datasheet.modes`. `tools/build_docs.py` renders a Rates row and a parameter block per mode; records without the fields are untouched. No schema change needed.
- `reference/gbc-part-number-scheme.md`: eighth module decoded, and a caveat that the legend differs between datasheet revisions — the QSFP28 page omits codes the QSFP-DD page lists, so an absent code is not evidence of an invalid field.

### The Ethernet mode is the sibling, to the digit
- All nineteen optical figures of the 100GBASE-LR4 table match `Q28SSLOLQE010CGP` exactly, as do the four wavelength windows, the eye mask and the 1.1544 A supply current. The two part numbers differ in position 4 alone, S against D. Recorded in `sibling_note`: same optics, one extra mode, not two designs.

### The OTU4 table prints two values per row and does not say why
- Every OTU4 row carries `a|b`. The datasheet never explains the notation. The values pair into two extinction ratio cases and three independent checks confirm it: each case's total launch power equals four times its per-lane maximum (2.9 dBm x 4 = 8.9 dBm, 4.0 dBm x 4 = 10.0 dBm), both cases give the same 7.8 dB budget, and both leave the same 1.5 dB between minimum receive power and sensitivity. Recorded as two named cases with the basis stated, since the datasheet does not name them.

### More throughput and more budget, both bought with FEC
- OTU4 runs 111.81 Gb/s against the Ethernet mode's 103.125 Gb/s on the same optics, at a clock tolerance of ±20 ppm against ±100 ppm, and its 7.8 dB budget does not suffer for it. The reason is the BER each mode is specified at: 5E-5 with FEC for OTU4, 1E-12 without FEC for Ethernet. `fec_required` is false for the module because the default Ethernet mode needs none; the per-mode answer is in `rates[].fec`. The two budgets are on different metrics — OMA for Ethernet, average power for OTU4 — and the derived block says so rather than inviting a direct comparison.

### Recorded from the datasheet rather than resolved
- Page 1 says "Maximum power consumption 4W"; the operating conditions table says 4.5 W. Half a watt apart in one document. 4.5 W is recorded, from the parameter table, and a host power budget should use it. The single-rate sibling's datasheet says 4.0 W.
- A minimum link distance of 2 m is stated. No other GBC datasheet in this dataset gives a lower bound; below it the receiver is overloaded.

### Empty coding register, published as such
- `data/compatibility/Q28DSLOLQE010CGP.json` has no records. No compatibility list arrived and the module is absent from the 2026-07-03 snapshot. The codings of `Q28SSLOLQE010CGP` are deliberately not carried across: coding identifies the part number to the host, and these are two part numbers however alike the optics.

## [0.9.0] - 2026-09-17

### Added
- Module `QDDSSLOCQE010CGP` (GBC Photonics QSFP-DD 400G-LR4-10, four CWDM lanes on duplex LC, EML + PIN) from datasheet v.230320.02E. Seventh module, second QSFP-DD.
- `reference/gbc-part-number-scheme.md`: the manufacturer's part number scheme, transcribed from page 7 of the datasheet, with every module in `data/modules/` decoded against it. Reference material, not a validated record. It is a second and independent description of each module, written by the manufacturer and carried on the label, so it serves as a cross-check on the transcriptions. All seven decode without contradiction.

### The name says LR4, the optics say CWDM
- The lane windows are 1264.5-1277.5, 1284.5-1297.5, 1304.5-1317.5 and 1324.5-1337.5 nm — the CWDM grid, the same four windows as `Q28SSLOCQD002CGP`, not the LAN-WDM grid that `Q28SSLOLQE010CGP` uses. The part number scheme confirms it independently: the bandwidth field here is `OC` (CWDM) where the QSFP28 LR4 carries `OL` (LAN-WDM). At 400G the LR4 name marks the reach class and the four-lane arrangement and does not carry the wavelength grid it carries at 100G. Recorded in `standard_note`; matching a 400G "LR4" to a 100G LR4 peer on wavelength would be wrong.

### Breakout claim not recorded as a capability
- The datasheet lists "4 x 100G-LR4 applications". The four lanes are wavelength-multiplexed onto one duplex pair, so they cannot be fanned out to four peers on separate fibres the way the DR4 module's parallel lanes can — separating them needs an external WDM demultiplexer. The phrase also mislabels the lanes, since each carries one wavelength and so would not itself be LR4. `breakout.supported` is null with the reasoning written out, not true.

### Recorded from the datasheet rather than resolved
- Transmitter minimum and receiver sensitivity are both two-part specifications, flat below a 1.4 dB penalty and sloped above it (`TDECQ - 1.1`, `TECQ - 8.2`). Only the flat region yields a single budget figure, 7.1 dB; the derived block says why no single number covers the rest.
- Note 2 on the transmitter table defines Ceq from IEEE Std 802.3-2018 clause 121.8.5.3, but is attached to an OMA row expressed in TDECQ, and Ceq appears nowhere in the table. Orphaned, as on the 100G-LR1 module.
- The high speed electrical output table labels two rows "Differential Pk-Pk Input Voltage Tolerance" and "Differential Input Return Loss" while describing module outputs. Labels carried over from the input table above.
- FEC: the datasheet does not state the requirement in words. It specifies sensitivity against the BER of IEEE Std 802.3cd clause 140.1.1 rather than an error-free figure. `fec_required` is true with that basis stated.

### Empty coding register, published as such
- `data/compatibility/QDDSSLOCQE010CGP.json` has no records. This module arrived with a datasheet and no compatibility list, and it is not in the register snapshot of 2026-07-03. Not even the native GBC coding is assumed, since for the other modules that row comes from their product pages. An empty register is a fact about what is known, and it is published rather than filled.

### Not changed
- No new test records, no measured batches for this module.

## [0.8.0] - 2026-09-17

### Changed
- Coding registers of `Q28SSLOCQD002CGP`, `Q28SMM85QV010CGP`, `Q28SML85QV010CGP`, `Q28SSLOBSE010CGP` and `QDDSSMOBQE0-5CGP` rebuilt from the GBC Photonics coding register (snapshot 2026-07-03) instead of the product-page list: 101 records in total across six modules (70 compatible, 11 conditional, 12 untested, 8 incompatible), each with a register row id. Product-page rows with no register entry are kept and marked `vendor-published-list`.
- Register notes translated to English with customer and person names removed; internal ticket references kept as evidence pointers.
- Hosts generalized to more than one port type: field `qsfp28_ports` renamed `port_count`, new `form_factors` per file; module pages list only hosts whose port type matches the module. Schema `hosts.schema.json` updated (breaking for consumers of that field).

### Added
- `data/hosts/*-qsfpdd.json`: 9 vendor files, 110 host models with 400GBASE-X QSFP-DD ports (netbox devicetype-library), for the QSFP-DD DR4 module.
- OEM classes rebuilt from the OEM optics catalogue plus the register: SR4 39 part numbers, CWDM4 24, SWDM4 9, LR1 15, 400G DR4 7 (137 in total with LR4), each marked equivalent or variant with the reason (single-lambda, BiDi, FR/DR reach, FR4/LR4/LR8/SR8 PMDs, industrial temperature, extended reach).
- Six field-report test records backfilled from register notes with a date: Extreme X690 with CWDM4 (partial, EXOS 32.6/32.7 required, T-2023-02-00-0006), Huawei CE6881-48S6CQ with SWDM4 (pass, firmware recorded, T-2023-12-21-0007), Arista with SWDM4 (pass, T-2024-07-19-0008), Infinera with CWDM4 (pass, T-2024-08-00-0009), Nokia IXR/SR with CWDM4 (partial, FEC could not be enabled, T-2022-09-00-0010), Cisco Nexus 9000 with 400G DR4 (pass, T-2022-10-00-0011).
- Platforms: `extreme-x690`, `huawei-ce6881-48s6cq`, `infinera-unspecified`, `nokia-ixr-sr`, `cisco-nexus-9000`.
- Incompatibilities published: H3C JL274A (SR4) and H3C CWDM4 coding (checksum), Aruba/HPE 845966-B21 (SR4, checksum), Dell SR4 for one series, Cisco Nexus 9300 with dedicated CWDM4 coding (use LR4 coding), Cisco NCS 540 with LR1.

### Not changed
- No lab-test records and no measured batches. Operators of the backfilled field tests are not recorded; records are reviewed against the register by Maciej Pałka.

## [0.7.0] - 2026-09-17

### Added
- Module `Q28SSLOBSE010CGP` (GBC Photonics QSFP28 100G-LR1, single wavelength PAM4, EML, LC duplex) from datasheet v.210401.01E. First single-lane module in the dataset.
- `data/compatibility/Q28SSLOBSE010CGP.json`: 6 host-vendor codings plus the native GBC coding, all host rows `untested`.
- `data/oem-modules/100g-lr1-qsfp28.json`: 3 OEM part numbers. Extreme, Juniper and NVIDIA / Mellanox are in the register with no part number of their own, and so is the GBC row.

### Cross-reference corrected
- `data/oem-modules/100gbase-lr4-qsfp28.json` listed Cisco `QSFP-100G-LR-S` as a variant of LR4 with "no coding for this exact part number in the register". True of the LR4 register, and misleading on its own: the part is single-lambda PAM4 and the coding for it is in this release, on this module. The note now points there.

### Receiver type is not recorded, because it is not stated
- Neither the datasheet nor the product page says what the detector is. Every other GBC module in this dataset names it ("PIN and TIA array on the receiver side") and every other product page has a receiver row; this one has neither. `receiver` is null with the gap explained, rather than filled with the ordinary answer. `tools/build_docs.py` now prints "not stated" instead of "None" for a missing transmitter or receiver.

### Recorded from the datasheet rather than resolved
- The feature list says "4x25G electrical interface", which for a single-lambda output implies a gearbox. The electrical table contradicts it, annotating eye figures "@TP4, all 3 PAM4 eyes" — PAM4 has three eyes, NRZ has one. The eye values themselves (0.57 UI, 228 mV) are the NRZ figures used on the SR4 and SWDM4 datasheets here, while the annotation matches the DR4 datasheet. One of the two is carried over from another document.
- Note 4 reads "Transmitter reflectance is defined looking into the transmitter" but is attached to the optical return loss row, and no transmitter reflectance row exists in the table. The note is orphaned.
- The launch power limit has two values selected by extinction ratio: -0.7 dBm at ER of 4.5 dB or better, -0.6 dBm below it. The datasheet's own ER minimum is 3.5 dB, so a compliant module can fall either side.

### Compared with the LR4 module in this dataset
- Both reach 10 km on SMF. LR4 does it with four 25G NRZ carriers, a 7.3 dB budget and no FEC requirement. This one does it with one 53.125 GBd PAM4 carrier, a 6.8 dB budget and a hard host-FEC dependency — sensitivity is specified at 2.4 x 10^-4 BER, the KP4 threshold. The trade is one laser instead of four; it is a cost and sparing argument, not a performance one, and the record says so.

### Not changed
- No new test records, no measured batches. All six modules in the dataset remain datasheet-only.

## [0.6.0] - 2026-09-17

### Added
- Module `Q28SML85QV010CGP` (GBC Photonics QSFP28 100G-SWDM4, VCSEL + PIN, duplex LC) from datasheet v.220809.02F. Second module that is an MSA rather than an IEEE PMD, and the first with per-lane optical figures that differ between lanes.
- `data/compatibility/Q28SML85QV010CGP.json`: 7 host-vendor codings plus the native GBC coding, all host rows `untested`.
- `data/oem-modules/100g-swdm4-qsfp28.json`: 1 OEM part number. Aruba, Broadcom, Cisco, Extreme, Huawei and Juniper are in the register with no part number of their own, and so is the GBC row itself.

### Recorded from the datasheet rather than resolved
- The module runs four wavelengths — 850, 880, 910 and 940 nm — not one. The product page gives "850 nm" for both transmit wavelength and transmission method, and the datasheet's own feature bullet says "4x25Gb/s 850mm VCSEL-based transmitter", with a unit typo and the same simplification. The optical table is unambiguous and is what the record carries.
- Reach is 75 m on OM3, 100 m on OM4 and **150 m on OM5**. Only the OM4 figure reaches the product page. OM5 is the fibre grade SWDM was designed around, so leaving it out understates the module; OM3 at 100 m overstates it.
- Per-lane figures are not interchangeable: TDEC rises from 3.3 dB at 850 nm to 4.2 dB at 940 nm, and back-to-back sensitivity falls from -8.2 to -8.8 dBm across the same lanes.
- The second optical block is headed "Transmitter" in the datasheet. Note 4 makes clear it is the receiver. Recorded as printed with the error flagged.
- The four receiver output swing ranges are printed without numbers, and note 2 calls 400-800 mV "Range 2" while it is the third row printed. The rows are kept in printed order; the record warns that range numbers should not be sent to a host on its authority.
- Vertical eye closure is printed in the Minimum column, as on two earlier modules.

### Tightest link in the dataset
- The datasheet states its own channel insertion loss allowance, 1.8 dB, so for once the budget does not depend on a standard document nobody here holds. Stressed OMA budget at maximum TDEC is 2.2 dB, leaving **0.4 dB of margin** — 0.3 dB on the 850 nm lane, where 1.9 dB of loss is allowed. The record also carries the -5.5 dBm TxOMA floor row with a note that it is not to be subtracted from the stressed sensitivity as if it were an operating launch power.

### Not changed
- No new test records, no measured batches. All five modules in the dataset remain datasheet-only.

## [0.5.0] - 2026-09-17

### Added
- Module `QDDSSMOBQE0-5CGP` (GBC Photonics QSFP-DD 400GBASE-DR4, EML + PIN, MPO-12) from datasheet v.210907.02E. First QSFP-DD, first PAM4 and first 400G entry in the dataset.
- `data/compatibility/QDDSSMOBQE0-5CGP.json`: 5 host-vendor codings plus the native GBC coding, all host rows `untested`.
- `data/oem-modules/400gbase-dr4-qsfp-dd.json`: 2 OEM part numbers. Cisco, Edgecore and UfiSpace are in the register with no part number of their own and so have no row.
- Module records gained a `breakout` block. `tools/build_docs.py` renders it as an "Operating modes" row for modules that have one; modules without the field are unaffected. No schema change was needed — `module.schema.json` pins only a core set of fields and leaves the descriptive ones to the data, as it already does for `modulation` and `transmitter`.

### Record id differs from the part number
- The manufacturer part number is `QDDSSMOBQE0.5CGP`, with a dot. `module.schema.json` restricts ids to `^[A-Z0-9-]+$` and the validator requires the file name to match the id, so the record id is `QDDSSMOBQE0-5CGP` and the literal part number is kept in a new `part_number` field. The coding register still shows the dotted form to host operators.

### Recorded from the datasheet rather than resolved
- The datasheet names the module three ways: part description "SINGLE RATE 400GbE", feature list "Single-Mode 4x100G 500m", applications "4 x 100G-DR applications". These are operating modes of one device, not a contradiction, and the `breakout` block says so rather than picking one.
- Four of the datasheet's own notes mark figures as informative rather than design limits: minimum average launch power, minimum average receive power, and the unstressed receiver sensitivity — the last defined for a transmitter with SECQ of 0.9 dB, which this module does not promise. The derived block repeats the caveat so the 3.6 dB budget is not read as margin.

### Not changed
- No new test records, no measured batches. All four modules in the dataset remain datasheet-only.

## [0.4.1] - 2026-09-17

### Added
- Engineering review attribution: `reviewed_by` on the module record and coding register, `verified_by` on the five backfilled test records (Maciej Pałka, engineer, SalumanusPlus). `operator` stays `null` where the register did not record it.
- `examples/show-interface-transceiver-detail.example.txt`: hand-written, simulated example of the CLI capture layout expected with a `lab-test` record. Banner states it is not from equipment; no record references it.

## [0.4.0] - 2026-09-17

### Added
- Module `Q28SMM85QV010CGP` (GBC Photonics QSFP28 100GBASE-SR4, 850 nm VCSEL + PIN, MPO) from datasheet v.200903.01. First multimode and first parallel-optics module in the dataset.
- `data/compatibility/Q28SMM85QV010CGP.json`: 18 host-vendor codings plus the native GBC coding. Source is the vendor published compatibility list, so every host row is `untested`. New register vendors: Broadcom, ECI.
- `data/oem-modules/100gbase-sr4-qsfp28.json`: 15 OEM part numbers (14 equivalent, 1 variant). Broadcom, Emerge and UfiSpace are in the register with no part number of their own and so have no row.

### Recorded from the datasheet rather than resolved
- The module carries two receiver sensitivities: -11 dBm at BER < 5E-5 and -7.5 dBm at BER < 1E-12. Both are kept. The derived block computes a link budget from each: 2.6 dB with RS-FEC, and **-0.9 dB without it** — at the worst-case end of the launch window the link does not close uncoded, before any fibre or connector loss. That is the numeric form of the Clause 91 RS-FEC requirement.
- Datasheet note 1 reads "The optical power is launched into OM3 SMF". OM3 is multimode, SMF is single-mode. Transcribed as printed.
- Reach is 70 m on OM3 and 100 m on OM4. The product page gives only the 100 m figure; both are recorded, since substituting OM3 at full OM4 length is the common misapplication.

### Noted for substitution
- The Extreme cross-reference `100G-QSFP28-SR4-I` is the industrial-temperature part (-40 to 85 C) while this module is commercial (0 to 70 C). Marked `variant`, with the mismatch stated in both the register and the OEM list.

### Not changed
- No new test records, no measured batches. All three modules in the dataset remain datasheet-only.

## [0.3.0] - 2026-09-17

### Added
- Module `Q28SSLOCQD002CGP` (GBC Photonics QSFP28 100G-CWDM4, 2 km, DML/DFB + PIN) from datasheet v.200903.02. Second module in the dataset and the first that is not an IEEE 802.3 PMD: CWDM4 is an MSA, so `ieee` is null and the reason is recorded in the module file.
- `data/compatibility/Q28SSLOCQD002CGP.json`: 13 host-vendor codings plus the native GBC coding. Source is the vendor published compatibility list, not a coding register snapshot, so every host row is `untested` — the list shows that coding exists, nothing about confirmation.
- `data/oem-modules/100gbase-cwdm4-qsfp28.json`: 12 OEM part numbers of the 100G CWDM4 QSFP28 class. Edgecore is omitted: it appears in the register with no part number of its own.

### Fixed
- Aruba part number recorded as `R0Z30A`; the source list prints `ROZ30A` with a letter O.
- `tools/build_docs.py` no longer fails on a `derived` entry that is not an object, and stops printing `None` for a missing `product_url` or `ieee`.

### Not changed
- No new test records, no measured batches. Both modules in the dataset remain datasheet-only.

### Known conflict in the source
- The datasheet gives the receiver damage threshold as 5.5 dBm in Absolute Maximum Ratings and 3.5 dBm in Optical Characteristics, for the same symbol. Both are recorded; the conservative figure applies until the manufacturer clarifies.
- VECP, J2 and J4 are printed in the Minimum column where a limit would be expected. Transcribed as printed.

## [0.2.0] - 2026-09-17

### Added
- `data/oem-modules/100gbase-lr4-qsfp28.json`: 46 OEM part numbers of the 100GBASE-LR4 QSFP28 class from 20 vendors (32 equivalent, 14 variants), each cross-referenced to the coding register; 19 equivalents have no coding yet (Allied Telesis, Brocade, Zyxel, H3C WDM1300, Juniper QSFP-100GBASE-LR4 / LR4-C, Cisco QSFP-100G-LR4 without -S).
- `data/hosts/`: 17 vendor files, 450 host models with 100GBASE-X QSFP28 ports from the netbox devicetype-library (imports 2026-04-17 to 2026-09-09), with YAML path and hash per model; one manual entry (Cisco Catalyst 9500 family) marked as such.
- Schemas `hosts.schema.json`, `oem-modules.schema.json`; validator cross-checks OEM coding status against the register and host vendors against register vendors.
- Generated pages `docs/hosts/<vendor>.md`; module page gained "OEM part numbers" and "Host models with matching ports" sections; matrix page gained a host coverage table.

### Not changed
- No new test records. Host model lists are reference data, not test results.

## [0.1.0] - 2026-09-17

### Added
- Schema for modules, platforms, coding compatibility registers and test records.
- Module `Q28SSLOLQE010CGP` (GBC Photonics QSFP28 100GBASE-LR4, EML+PIN) from datasheet v.221114.01H.
- Coding register for `Q28SSLOLQE010CGP`: 30 host-vendor codings (24 compatible, 1 conditional, 3 untested, 2 incompatible), snapshot 2026-07-03.
- Field reports backfilled from the vendor register: Arista (pass), Ciena 5120 with XCVR-Q10V31 (pass) and XCVR-Q10V01 (fail), Infinera MXP200GOTN (pass), Nokia 7360 ISAM FANT (pass).
- Platforms: `arista-unspecified`, `ciena-5120`, `infinera-mxp200gotn`, `nokia-7360-isam-fant`.
- Tooling: `tools/validate.py`, `tools/build_docs.py`, CI workflow, issue form.
- Languages: `en` canonical, `de` and `pl` labels.

### Known gaps
- No `lab-test` records yet; backfilled records have no module serial, firmware or operator.
- No measured batches yet; module values are datasheet limits.
