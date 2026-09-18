# GBC Photonics part number scheme

Source: page 7 of the GBC Photonics QSFP-DD datasheet v.230320.02E ("Reading
Part Number of GBCPhotonics transceiver"), the copy linked from
`data/modules/QDDSSLOCQE010CGP.json`. The same page appears in every GBC
datasheet this dataset draws on.

This file is reference material, not a validated record. It is here because the
scheme is a second, independent description of every module in
`data/modules/` — written by the manufacturer, encoded in the part number the
customer reads off the label. Where it agrees with a datasheet, a transcription
error is unlikely. Where it disagrees, one of the two is wrong and that is worth
knowing.

## Fields

Sixteen characters, in this order:

> **The field widths are not fixed.** For the fixed-channel WDM parts the bandwidth field runs three
> characters and absorbs the transmission-method position: `Q28SSL091E025CGP` reads `091` as
> channel 91 on the O-band grid, with no separate transmission code. The scheme says so itself —
> its bandwidth list gives `0xx` for a channel number on the 100 GHz grid and `xxx` for one on the
> 50 GHz or O-band grid — but the diagram draws a two-character box. Total length stays 16.

| Position | Field | Values |
|---|---|---|
| 1-3 | Module type | `Q28` QSFP28 · `QDD` QSFP-DD 400G · `Q00` QSFP-DD 800G · `Q0D` QSFP-DD 2x100G · `Q4D` QSFP-DD 2x200G · `QSD` SFP-DD · also CFP, CFP2, CFP4, QSFP56, SFP28, SFP+, XFP |
| 4 | Data rate | `S` single rate — 400GbE or 200GbE or 100GbE or 40GbE or 25GbE · `D` dual rate — 400GbE/200GbE, 100GbE/OTU4, 40GbE/OTU3, or 10/25GbE · `M` multi rate |
| 5 | Medium type | `S` single-mode · `M` multimode · `U` universal (MM/SM) · `C` copper |
| 6 | Connector type | `L` LC/UPC · `S` SC/UPC · `M` MPO/MPT · `R` RJ45 · `F` fixed · `C` CS |
| 7-8 | Bandwidth | `85` 850 nm · `OC` CWDM (1271, 1291, 1311, 1331 nm) · `OL` LAN-WDM (1295.56, 1300.05, 1304.58, 1309.14 nm) · `OB` one wavelength in the O-band (1260-1360 nm) · `AL`/`BL` 4WDM-20 BiDi A/B side · `AB`/`BB` single lambda BiDi A/B side · `xx` CWDM single lambda · DWDM tunable codes `06`, `12`, `25`, `50`, `75`, `00` · WDM `27` 1270 nm, `33` 1330 nm |
| 9 | Transmission method | `S` single lambda · `Q` 4 lasers · `C` CWDM · `T` tunable · `W` WDM |
| 10 | Laser type | `V` VCSEL · `E` EML · `D` DFB/DML · `H` high power · `L` low power consumption · `0` no laser |
| 11-13 | Distance | multimode: `007` 70 m, `010` 100 m, `015` 150 m, `030` 300 m — single-mode: `0.5` 500 m, `002` 2 km, `010` 10 km, `020` 20 km, `025` 25 km, `040` 40 km, `080` 80 km — cables: `0.5` to `030` in metres — ACO/DCO: `DLH`, `DSH`, `AMH`, `ASH` |
| 14 | Operating case temperature | `C` commercial · `I` industrial |
| 15-16 | Vendor | `GP` GBC Photonics · `GE` GBC Photonics Ethernet Line |

The bandwidth codes beginning with the letter `O` are printed in the datasheet
in a font where letter O and digit zero are hard to tell apart. The part numbers
themselves use the letter, which matches the meaning: O-band.

## The legend is not identical in every datasheet

The QSFP28 datasheet v.240802.01L sharpens two laser codes that the other pages leave vague:
`H` is EML high power, not just "high power", and `L` is DFB/DML low power, not "low power
consumption". It also reads `W` as WDM (BiDi) where the QSFP-DD page says only WDM. Later
revisions are the better authority on a code both pages carry.

This file is built from the QSFP-DD datasheet v.230320.02E. The QSFP28 datasheet
v.201029.02H carries the same page with a narrower legend: its data rate entry omits the
400GbE/200GbE pairing, and its distance list omits `007` (70 m), `0.5` (500 m) and `020`
(20 km) while adding cable types under bandwidth. The two agree on every code they both
list, and each appears to enumerate the range its own series covers. So a code absent from
one page is not evidence that it is unused — check the legend on the datasheet of the part
in hand before concluding that a field is invalid.

The QSFP28 datasheet v.221026.01L settles that last point with a direct counter-example from
the same series. Its distance list carries `0.5` (500 m), `007` (70 m) and `020` (20 km) — the
three codes v.201029.02H omits — so the omission belongs to that one older revision and not to
the QSFP28 series. Its module-type list also adds three breakout codes absent from the table
above: **`Q05`** QSFP-DD 400G to 2x QSFP56 200G, **`Q55`** QSFP-DD 400G to 8x SFP56 50G, and
**`QQ2`** QSFP-DD 200G to 2x QSFP28 100G. No part in this dataset uses any of them.

**Codes read differently across revisions, unresolved.** The legend is a small graphic and
three entries do not read the same way on every copy: the QSFP-DD 2x100G and 2x200G module
types appear as `Q0D`/`Q4D` on one page and `Q2D`/`4QD` on another, and the 100 GHz tunable
spacing appears as `00` on one and `80` on another. Nothing in `data/modules/` uses any of
these six codes, so no record depends on which reading is right. They are flagged rather than
picked, and the table above keeps the earlier reading.

## Decoded against the dataset

Every module in `data/modules/` decodes without contradiction **except one**. Checked
2026-09-17 and re-checked 2026-09-18 against the records as written.

The exception is `QDDSMM85QV010CGP`, whose transmission-method position says four lasers on an
eight-lane module — see "The transmission method field has now been wrong once" below. The table
marks it. Until that part arrived the claim above held for every record, and the file said so
without qualification; it no longer can.

| Part number | Standard | Module | Medium | Connector | Bandwidth | Lasers | Laser | Distance |
|---|---|---|---|---|---|---|---|---|
| `QDDSSL75TEDSHCGP` | 400ZR | QSFP-DD | single-mode | LC/UPC | **DWDM tunable 75 GHz** | tunable | EML* | DCO short haul |
| `Q28SML85QV010CGP` | 100G-SWDM4 | QSFP28 | multimode | LC/UPC | 850 nm | 4 | VCSEL | 100 m |
| `Q28DML85DV010CGP` | 100G/40G SR-BiDi | QSFP28 | multimode | LC/UPC | 850 nm | **D — not in the legend** | VCSEL | 100 m |
| `Q28SMM85QV010CGP` | 100GBASE-SR4 | QSFP28 | multimode | MPO/MPT | 850 nm | 4 | VCSEL | 100 m |
| `QDDSMM85QV010CGP` | 400GBASE-SR8 | QSFP-DD | multimode | MPO-16/APC | 850 nm | **4 — wrong, is 8** | VCSEL | 100 m |
| `QDDSSLOLOE040CGP` | 400GBASE-ER8 | QSFP-DD | single-mode | LC/UPC | LAN-WDM | 8 | EML | **40 km** |
| `Q28SSLBBWE020CGP` | 100G-LR1-20 | QSFP28 | single-mode | LC/UPC | **BiDi B-side** | 1 | EML | 20 km |
| `Q28SSLABWE010CGP` | 100G-LR1 | QSFP28 | single-mode | LC/UPC | **BiDi A-side** | 1 | EML | 10 km |
| `Q28SSLBBWE010CGP` | 100G-LR1 | QSFP28 | single-mode | LC/UPC | **BiDi B-side** | 1 | EML | 10 km |
| `Q28SSLABWE020CGP` | 100G-LR1-20 | QSFP28 | single-mode | LC/UPC | **BiDi A-side** | 1 | EML | 20 km |
| `Q28SSLBBWE040CGP` | 100G-ER1-40 | QSFP28 | single-mode | LC/UPC | **BiDi B-side** | 1 | EML | 40 km |
| `Q28SSLABWE040CGP` | 100G-ER1-40 | QSFP28 | single-mode | LC/UPC | **BiDi A-side** | 1 | EML | 40 km |
| `Q28SSLALWE080CGP` | 100G-ZR4 BiDi | QSFP28 | single-mode | LC/UPC | **4WDM BiDi A-side** | 4 | EML | 80 km |
| `Q28SSLBLWE080CGP` | 100G-ZR4 BiDi | QSFP28 | single-mode | LC/UPC | **4WDM BiDi B-side** | 4 | EML | 80 km |
| `Q28DSLOLQE010CGP` | 100GBASE-LR4 / OTU4 | QSFP28 | single-mode | LC/UPC | LAN-WDM | 4 | EML | 10 km |
| `Q28DSLOLQE025CGP` | 100GBASE-eLR4 / OTU4 | QSFP28 | single-mode | LC/UPC | LAN-WDM | 4 | EML | **25 km** |
| `Q28SSL071E025CGP` … `Q28SSL105E025CGP`, incl. `Q28SSL083E025CGP` and `Q28SSL093E025CGP` | 100G O-band xWDM | QSFP28 | single-mode | LC/UPC | **channel number** | 1 | EML | 25 km |
| `Q28SSLOBSE0-5CGP` | 100GBASE-DR | QSFP28 | single-mode | LC/UPC | O-band, 1 λ | single lambda | EML | **500 m** |
| `Q28SSLOBSE002CGP` | 100G-FR | QSFP28 | single-mode | LC/UPC | O-band, 1 λ | single lambda | EML | **2 km** |
| `Q28SSLOBSE010CGP` | 100G-LR1 | QSFP28 | single-mode | LC/UPC | O-band, 1 λ | single lambda | EML | 10 km |
| `Q28SSLOCQD002CGP` | 100G-CWDM4 | QSFP28 | single-mode | LC/UPC | CWDM | 4 | DFB/DML | 2 km |
| `Q28SSLOCQD002CG**E**` | 100G-CWDM4 | QSFP28 | single-mode | LC/UPC | CWDM | 4 | DFB/DML | 2 km |
| `Q28SSMOBQD002CGP` | 100G PSM | QSFP28 | single-mode | **MPO/MPT** | O-band, 1 λ | 4 | DFB/DML | 2 km |
| `Q28SSL0xxE080CGP` | 100G DWDM 100 GHz | QSFP28 | single-mode | LC/UPC | **100 GHz channel no.** | 1 | EML | 80 km |
| `Q28**D**SLOLQE080CGP` | 100G-ZR4 / OTU4 | QSFP28 | single-mode | LC/UPC | LAN-WDM | 4 | EML | 80 km, 5.5 W, dual rate |
| `Q28SSLOLQE080CGP` | 100G-ZR4 | QSFP28 | single-mode | LC/UPC | LAN-WDM | 4 | EML | 80 km, 5.5 W |
| `Q28SSLOLQL080CGP` | 100G-ZR4 | QSFP28 | single-mode | LC/UPC | LAN-WDM | 4 | **L — power class, not laser** | 80 km, 4.5 W |
| `Q28SSLOLQE040CGP` | 100G-4WDM-40 | QSFP28 | single-mode | LC/UPC | LAN-WDM | 4 | EML | 40 km |
| `Q28SSLOLQE020CGP` | 100G-eLR4 | QSFP28 | single-mode | LC/UPC | LAN-WDM | 4 | EML | 20 km |
| `Q28SSLOLQE010CGP` | 100GBASE-LR4 | QSFP28 | single-mode | LC/UPC | LAN-WDM | 4 | EML | 10 km |
| `Q28SSLOLQ**D**010CGP` | 100GBASE-LR4 | QSFP28 | single-mode | LC/UPC | LAN-WDM | 4 | **DFB/DML** | 10 km |
| `QDDSSLOCQE002CGP` | 400G-FR4 | QSFP-DD | single-mode | LC/UPC | CWDM | 4 | EML | 2 km |
| `QDDSSLOLOE010CGP` | 400GBASE-LR8 | QSFP-DD | single-mode | LC/UPC | LAN-WDM | **8** | EML | 10 km |
| `QDDSSLOCQE010CGP` | 400G-LR4-10 | QSFP-DD | single-mode | LC/UPC | **CWDM** | 4 | EML | 10 km |
| `QDDSSMOBQE002CGP` | 4x100G-FR1 | QSFP-DD | single-mode | MPO/MPT | O-band, 1 λ | 4 | EML | 2 km |
| `QDDSSMOBQE0-5CGP` | 400GBASE-DR4 | QSFP-DD | single-mode | MPO/MPT | O-band, 1 λ | 4 | EML | 500 m |
| `QDDSSMOBQE010CGP` | 4x100G-LR1 | QSFP-DD | single-mode | MPO-12 | O-band, 1 λ | 4 | EML | **10 km** |

## The tunable and coherent codes, exercised

`QDDSSL75TEDSHCGP` is the first part here to use three groups of codes that had never appeared in
the dataset: the DWDM tunable bandwidth values (`06`/`12`/`25`/`50`/`75`/`00`), `T` for tunable in
the transmission method, and the ACO/DCO distance codes (`DLH`/`DSH`/`AMH`/`ASH`) in place of a
length. All three decode cleanly and agree with the datasheet: 75 GHz spacing, tunable, DCO short
haul. The scheme holds outside the direct-detect families it was first checked against.

Two limits show up at the same time. The bandwidth field records **one** spacing, `75`, for a
module the datasheet says supports both 75 and 100 GHz. And the laser field says `E`, EML, for a
coherent transmitter that cannot be an EML — see the module record. The asterisk in the table
below marks that second point.

## The laser field carries a power class, and it does not always fit

The legend pairs laser type with a power class: `E` is EML, `H` is EML high power, `D` is DFB/DML,
`L` is DFB/DML low power. There is no code for an EML at low power, and `Q28SSLOLQL080CGP` needs
one — its description reads "EML+PIN SOA" and "LOW POWER 4.5W".

**Corrected 2026-09-18.** This file previously called that a mismatch: the field said DFB/DML, the
description said EML, and it was counted as one of two proven instances where position 10 cannot be
trusted. `Q28SSLOLQE080CGP` arrived and showed what is really going on. It is a second, real,
orderable ZR4 at 80 km, with the same four LAN-WDM lanes, the same 8.0 to 12.5 dBm total launch, the
same 6 dB extinction ratio, the same -28 dBm sensitivity and the same 30.0 dB budget — and **5.5 W
against the other's 4.5 W**. So the pair is a power pair. GBC is using `L` for the low-power half of
its legend meaning and disregarding the DFB/DML half, on a family the legend has no code for. The
field is not written wrongly here; it is written with half its meaning.

That leaves **one** genuine laser-field mismatch in this dataset, `QDDSSL75TEDSHCGP`, whose `E`
claims an EML for a coherent transmitter that cannot be one.

**The ZR4 parts make a matrix, and it shows what these two fields are for.** Three of them are held
here and two positions separate them: position 4 carries the rate — `S` single, `D` dual rate with
OTU4 — and position 10 carries the power class.

| | `S` single rate | `D` dual rate 100GbE/OTU4 |
|---|---|---|
| `E` — 5.5 W | `Q28SSLOLQE080CGP` | `Q28DSLOLQE080CGP` |
| `L` — 4.5 W | `Q28SSLOLQL080CGP` | not seen — would read `Q28DSLOLQL080CGP` |

All three give the same 30.0 dB budget from identical optical figures. **Neither field describes the
optics at all here.** Position 4 buys OTU4 framing and position 10 buys a watt, and the published
prices move accordingly — 1227.20 USD for single rate at 5.5 W against 1848.00 USD for dual rate.
A reader who decodes these part numbers expecting the letters to say something about the light will
find nothing, and a reader who ignores them orders the wrong product.

**The correction makes the page defect worse, not better.** The product page for
`Q28SSLOLQL080CGP` prints the part number twice and the two copies differ at position 10 and nowhere
else — `...QL080...` in the product code field, `...QE080...` in the key features line. That is not
hesitation over an ambiguous code: **the key features line names a different real product**, the
5.5 W sibling. A typo produces a sixteen-character string nobody sells, and order entry catches it.
Naming the wrong sibling produces a valid order for the wrong module, and nothing catches it until
the power budget of a line card does. Order against the product code field.

The same thing may be happening on a second page and this file cannot yet say. `Q28SSLOLQE040CGP` is
printed as `...QD040...` — `D`, DFB/DML — in the GBC row of its own compatibility list, against `E`
in its product code and in a datasheet that says EML+APD. That was read as a second typo. In light of
the ZR4 pair it should be re-checked: **if a `Q28SSLOLQD040CGP` exists, that page is naming a sibling
too.** No datasheet for such a part is held here.

Position 10 therefore carries three different risks at once, and they need separating. It can be
written with only half its legend meaning (`L` on the ZR4 pair). It can be simply wrong
(`QDDSSL75TEDSHCGP`). And it can be the **only** thing distinguishing two products that are both
real and both orderable — the ZR4 power pair, and `Q28SSLOLQE010CGP` against `Q28SSLOLQD010CGP`,
where it separates an EML from a DML. A number copied from anywhere but the product code field
should be checked against the datasheet before it reaches an order form.

## Where the names confuse, the part numbers do not

GBC sells two 400G parts at 2 km that a catalogue name will not tell apart:

- `QDDSSMOBQE002CGP` — `M` MPO, `OB` one wavelength in the O-band: four lanes on four fibre pairs,
  sold as 4xFR1.
- `QDDSSLOCQE002CGP` — `L` LC, `OC` CWDM: four wavelengths on one duplex pair, sold as FR4.

Same band, same reach, same modulation, and they do not interoperate — one parallelises, the other
multiplexes. The part numbers differ in exactly the two fields that decide it, positions 6 and 8:
connector and wavelength plan. Reading those two characters settles in a second what the product
names leave ambiguous.

The same family also shows the scheme outperforming the marketing. `QDDSSLOCQE002CGP` and
`QDDSSLOCQE010CGP` differ only in the distance field and both carry `OC`, CWDM. The 2 km part is sold
as FR4, which is a CWDM PMD and therefore correct; the 10 km part is sold as LR4, which is not — real
LR4 is LAN-WDM. One naming is right and one is wrong, and the `OC` in both says so either way.

## A code seen in use before its module reached the dataset

The transmission method list includes `0` for eight lasers, and until 2026-09-18 nothing in this
catalogue used it. `QDDSSLOLOE010CGP` does: `QDD | S | S | L | OL | O | E | 010 | C | GP` reads as a
single-rate single-mode QSFP-DD on LC, LAN-WDM, **eight lasers**, EML, 10 km, commercial. Eight
LAN-WDM lanes on a duplex pair at 400G over 10 km is 400GBASE-LR8, and the product title says LR8.
The scheme predicted the interface from the part number alone, before any datasheet for it was held.

Its datasheet arrived on 2026-09-18 and the record now exists; the decode held in every field. The
paragraph is kept because it shows the scheme naming an interface before any document for it was in
hand. The original wording follows.

No module record existed at the time, because `module.schema.json` requires a datasheet and none had
been found — the file name slug is derivable from the pattern the other QSFP-DD parts follow, but the
three numeric identifiers in it are not, and probing did not turn it up. The part is listed here so
the eight-laser code is not recorded as unused.

## A part number sold with a field left blank

`Q28SSL0xxE080CGP` is the first entry here that is not a part number at all. The product page sells
it under that literal string and tells the buyer to state the channel number when ordering; the
datasheet's ordering table carries the same template row, `xxch 19x.x0THz`. The two characters are
filled in at order time, giving `Q28SSL034E080CGP` and so on.

It is also the first part to use the `0xx` bandwidth form — the legend's DWDM Fixed entry, `0xx` for
a channel number on the 100 GHz grid, against `xxx` for one on the 50 GHz or O-band grid. The O-band
family exercises the second; nothing had exercised the first. Both are three characters and both
absorb the transmission-method position, exactly as the field-width warning near the top of this file
says.

**What the scheme cannot tell you here is which channels exist.** The bandwidth field has room for
any two digits and nothing published — not the page, not the datasheet — enumerates the channels
GBC will build. For the O-band family the ordering table at least listed eight, and even there two
more turned out to be sold. Here it lists none.

## The laser field is the one you cannot trust and cannot skip

This file has told readers since it was written not to trust position 10 without the datasheet, on
two proven instances where the printed code contradicts the document. On 2026-09-18 the other half
of the story arrived.

`Q28SSLOLQD010CGP` and `Q28SSLOLQE010CGP` differ in **exactly one character**, and it is position 10:
`D` for DFB/DML against `E` for EML. Both are 100GBASE-LR4 at 10 km on the same four LAN-WDM lanes.
They are two orderable products at two prices, and nothing else in the sixteen characters
distinguishes them. Every optical figure the two datasheets share is identical — same launch window,
same OMA, same TDP, same sensitivities, same 7.3 dB budget — and what the field actually buys is
**half a watt**: 3.5 W against 4.0 W, plus half a decibel of extinction ratio given back.

So position 10 is the field that is sometimes wrong **and** the field that decides which of two real
products you receive. Those two facts do not cancel; they compound. Reading it and believing it can
give you the wrong module; ignoring it can too. The rule that follows is narrow and unavoidable:
**on any part whose optics matter, confirm position 10 against the datasheet of the part in hand,
and never infer it from a sibling.**

## The transmission method field has now been wrong once

Position 10, the laser field, has been the one this file told readers not to trust without the
datasheet. On 2026-09-18 position 9 joined it.

`QDDSMM85QV010CGP` reads `QDD | S | M | M | 85 | Q | V | 010 | C | GP`: single-rate multimode
QSFP-DD on MPO, 850 nm, **four lasers**, VCSEL, 100 m, commercial. The module has eight. Its
datasheet says "8 channels full-duplex transceiver module", the interface is 400GBASE-SR8 and the
host side is 400GAUI-8. The legend's code for eight lasers is `0`, and `QDDSSLOLOE010CGP` uses it
correctly in that position.

**The part number shows how it happened.** `QDDSMM85QV010CGP` is `Q28SMM85QV010CGP` — the 100G SR4
module in this dataset — with `Q28` changed to `QDD` and nothing else touched. The two differ at
positions 2 and 3 alone. Doubling the lane count did not reach position 9.

Two consequences for anyone decoding a GBC part. The scheme cannot distinguish SR4 from SR8 except
through the form-factor field, so a reader who looks at position 9 to count lanes gets the wrong
answer on this part. And the earlier finding about position 10 is no longer a special case: **two
of the sixteen positions have now been caught carrying a value contradicted by the datasheet, and
both are in the four characters that describe the optics.**

**A second position-9 finding, and this one is not a wrong code but a missing one.**
`Q28DML85DV010CGP` reads `D` in the transmission-method position, and the legend printed on page 9
of that module's own datasheet does not define `D` there at all — it lists `S`, `Q`, `C`, `T` and
`W`, and `W` is the BiDi code the single-mode BiDi parts here use correctly. The module is BiDi.
Whether `D` is an undocumented code for its dual-wavelength arrangement or `W` belongs in the slot,
no document held here says. So position 9 can be wrong for the module and it can also carry a
character the legend never explains. Decode the form factor, medium,
connector, bandwidth, distance and temperature with confidence. Check positions 9 and 10 against
the datasheet every time.

## A second pair of BiDi side codes, and a reach baked into a code that is not the reach

The bandwidth field carries four BiDi side codes: `AB`/`BB` for single-lambda BiDi and `AL`/`BL` for
4WDM BiDi. Until 2026-09-18 only the first pair had been seen — the four single-lambda BiDi pairs in
this dataset all read `AB` or `BB`, one wavelength each way.

`Q28SSLALWE080CGP` and `Q28SSLBLWE080CGP` are the first to use `AL` and `BL`. They put **four**
LAN-WDM wavelengths each way on one fibre, eight in all, which is what those codes are for.

**But the legend spells the entry "4WDM-20 BiDi A-Side", and these are 80 km modules.** The `-20` is
part of the legend text, not part of what the code asserts about the part: the distance field reads
`080` and governs. So `AL`/`BL` say *four wavelengths, this side of a BiDi pair* and nothing
trustworthy about reach — a code used for part of its printed meaning, like the `L` power class on
the single-rate ZR4 pair. Read the distance field for distance, every time.

Position 9 on both parts reads `W`, WDM (BiDi), correctly.

## The vendor field is not decoration

Positions 15-16 have read `GP` on every part in this dataset since it started, and the legend has
always listed a second value: `GE`, GBC Photonics Ethernet Line. On 2026-09-18 the first part to
use it arrived. `Q28SSLOCQD002CGE` is `Q28SSLOCQD002CGP` in all fourteen preceding characters —
same module type, medium, rate, connector, CWDM bandwidth, four lasers, DFB/DML, 2 km, commercial
— and differs only in that suffix. Both are 100G CWDM4 QSFP28 parts at 2 km from the same maker.

That makes the vendor field the one position where two characters separate two products rather
than describing one. What it separates is worth knowing before quoting either: the two datasheets
agree on every transmitter figure they both print and on the unstressed receiver sensitivity, so
both give a 6.0 dB unstressed budget — but the Ethernet Line sheet publishes no stressed receiver
sensitivity, no stressed receive eye mask, no VECP, no J2/J4 jitter tolerance, no OMA-minus-TDP
limit and no electrical characteristics table at all. A stressed budget exists for one part and
not the other. Their compatibility evidence differs by more: nineteen graded register rows against
a published list of one. None of that is in the part number, and none of it can be inferred from
the fourteen characters the two share.

**So the two-character suffix is a product-line boundary, not a brand stamp.** Decoding the other
fourteen positions of a `GE` part tells you what the interface is and nothing about how well it is
documented or what it is coded for.

## What the decoding settles

**`QDDSSLOCQE010CGP` is named LR4 and is not LAN-WDM.** Its bandwidth field is
`OC`, CWDM, where the QSFP28 LR4 part carries `OL`, LAN-WDM. The datasheet's own
lane windows agree — 1264.5-1277.5, 1284.5-1297.5, 1304.5-1317.5 and
1324.5-1337.5 nm are the CWDM grid, the same four windows as the CWDM4 module in
this dataset. At 400G the name marks the reach class and the four-lane
arrangement; it does not carry the wavelength grid it carries at 100G. Anyone
matching a 400G "LR4" against a 100G LR4 peer on wavelength will be wrong.

**`Q28SML85QV010CGP` and `Q28SMM85QV010CGP` differ in one character.** `L` versus
`M` in position 6: duplex LC against MPO, SWDM4 against SR4. Two modules, both
100G multimode at 850 nm, one character apart in the ordering code, and they do
not interoperate. Worth knowing when reading a purchase order.

**`QDDSSMOBQE0-5CGP` carries `OB`, one wavelength in the O-band, with `Q`, four
lasers.** Four transmitters on the same wavelength is what parallel optics means,
and the scheme expresses it exactly. The record's `wdm: null` is consistent.

**One character separates a single-rate part from its dual-rate twin.** Position 4 is the only
difference between `Q28SSLOLQE010CGP` and `Q28DSLOLQE010CGP`: same QSFP28, same single-mode
duplex LC, same LAN-WDM grid, same four EML lasers, same 10 km, same commercial temperature.
The `D` adds OTU4 alongside 100GbE. A transposed character in an order is not a cosmetic error
here — it is the difference between a module that will carry OTU4 and one that will not.

The A/B substitution has been tested twice and held both times. `Q28SSLBBWE020CGP` was predicted from
`Q28SSLABWE020CGP` by swapping `AB` for `BB`, before its datasheet was in hand; the datasheet then
arrived and matched, wavelengths mirrored exactly. `tools/validate.py` now checks that mirror

The 40 km pair confirmed it a second time: `Q28SSLBBWE040CGP` was derived from
`Q28SSLABWE040CGP` in release 0.11.0, and its product page turned up in 0.23.0 with a transmit
wavelength of 1305 nm — the A-side's receive centre of 1304.58 nm, rounded. Juniper numbers its own
halves the same way, `QSFP-100G-ERBD-U` against `QSFP-100G-ERBD-D` on consecutive catalogue numbers,
so the pairing is a property of the interface rather than of one vendor's scheme.
whenever both sides of a pair are in `data/modules/`, so a one-nanometre slip in a transcription
fails the build instead of failing in a cage.

**Two BiDi families share a wavelength pair and are told apart only by distance.** The 10 km and
20 km pairs both run 1271 nm against 1331 nm; `Q28SSLABWE010CGP` and `Q28SSLABWE020CGP` differ in
nothing but the distance field. They are built to different MSA specifications, carry different
receiver thresholds and are coded separately, so matching wavelengths is not a licence to mix
them. The 40 km pair is the one that differs optically, on LAN-WDM.

**The bandwidth field is the only place a BiDi side is written down.** `Q28SSLABWE040CGP` carries
`AB`, single lambda BiDi A-side; the scheme's `BB` is the B-side, which implies
`Q28SSLBBWE040CGP` for the other end. A BiDi link needs one of each: the A-side transmits on
1309.14 nm and listens on 1304.58 nm, so two A-sides facing each other pass nothing. Neither the
product title nor the datasheet body says which side the part is. Only position 7-8 does.

**But `AB` does not say which wavelength pair.** `Q28SSLABWE020CGP` and `Q28SSLABWE040CGP` carry
the same `AB` and differ only in the distance field, and they are cut from different grids: the
20 km part works on CWDM 1271/1331 nm, 60 nm apart, the 40 km part on LAN-WDM 1309.14/1304.58 nm,
4.56 nm apart. Two A-side modules of the same family will not link to each other, and the part
number gives no warning. Read the wavelengths off the datasheet; the scheme does not carry them
for BiDi parts.

**The LAN-WDM family now has three members that differ in two character positions.**
`Q28SSLOLQE010CGP` is LR4 at 10 km, `Q28DSLOLQE010CGP` adds OTU4 at position 4, and
`Q28SSLOLQE020CGP` extends to 20 km at positions 11-13. Same grid, same connector, same four EML
lasers in all three. What the distance field changes here is not packaging but the transmitter and
receiver: the 20 km part launches 2.3 dB harder and hears 2.0 dB deeper, and nothing else in its
optical table moves. The scheme is a reliable guide to what a part is; it says nothing about how
much margin it has.

**A fourth family separated by the distance field alone.** `QDDSSMOBQE0-5CGP` and
`QDDSSMOBQE002CGP` are identical in every position but the distance, `0.5` against `002`, and the
optics behind them are close but not the same: four of the seventeen shared figures move, buying
four times the reach for 0.7 dB of budget. The pattern now holds across LAN-WDM (10/20 km), BiDi
(10/20 km) and parallel O-band (500 m / 2 km). In this catalogue the distance field is where a
transmitter and a receiver get better, not where a label changes.

**That family has three members, and it is the clean proof of the claim.** `QDDSSMOBQE010CGP`
joined it on 2026-09-18 at `010`, 10 km. All three sheets carry complete optical tables — the first
distance family here where that is true — and the numbers move monotonically with the field:
stressed OMA budgets of **1.1 dB at 500 m, 2.3 dB at 2 km and 4.8 dB at 10 km**, transmit OMAouter
minimum rising -0.8 → -0.2 → +0.7 dBm, stressed sensitivity deepening -1.9 → -2.5 → -4.1 dBm, and
optical return loss tolerance falling 21.4 → 17.1 → 15.6 dB the other way. Three points, one field,
no exceptions. Where the 500 m QSFP28 part and the 10 km LR8 left the claim untestable for want of
numbers, this family supplies them.

**A seventh, where the distance field moved and half the datasheet did not.** `Q28DSLOLQE010CGP`
and `Q28DSLOLQE025CGP` differ in the distance field alone, `010` against `025`, and both are dual
rate — 100GbE and OTU4, with a separate optical table for each mode. The Ethernet table behaves as
this section has been claiming: the OMA budget rises from 7.3 to 11.2 dB and the stressed budget
from 5.5 to 8.7 dB. **The OTU4 table is numerically identical between the two parts**, giving the
same 7.8 dB at both reaches. So within one pair of part numbers the field is load-bearing for one
framing and inert for the other. The 25 km record treats that as an open question rather than a
specification, because the OTU4 figures do not cover 25 km of fibre.

**A sixth, and the shorter-reach sheet is the broken one.** `QDDSSLOLOE010CGP` and
`QDDSSLOLOE040CGP` differ in one character, `010` against `040`, and their datasheets are one day
apart. The 40 km sheet decodes cleanly and reads cleanly; the 10 km sheet carries a receiver table
whose labels and values do not correspond, so no budget is derived for it. The pattern this file has
been recording — that the distance field is where a transmitter and a receiver get better — cannot be
checked across this pair either, for the same reason it could not be checked at 500 m: one of the two
documents does not supply the numbers. Twice now the distance field has been reliable and the
paperwork behind one end of the pair has not.

**A fifth such family, and the first with three members.** `Q28SSLOBSE0-5CGP`, `Q28SSLOBSE002CGP`
and `Q28SSLOBSE010CGP` differ only in the distance field — `0.5`, `002`, `010` — and they are the
single-lambda O-band QSFP28 parts at 500 m, 2 km and 10 km. The reading above is confirmed at the
two ends that have optical tables: unstressed OMA budgets of 4.3 dB at 2 km and 6.8 dB at 10 km,
2.5 dB of budget bought for five times the reach. It cannot be tested at 500 m, because that
datasheet carries no optical table at all — the series has a hole exactly where the shortest reach
is, and it is a documentation hole rather than a product one.

The three also disagree about their own pedigree, for what the scheme encodes identically. The 2 km
and 10 km sheets claim the 100G Lambda MSA (100G-FR and 100G-LR) and no IEEE clause; the 500 m sheet
claims IEEE 802.3cd and no MSA. Three parts, one field apart, citing two different bodies between
them — and GBC's own descriptions write DR1, FR1 and LR1, where neither the MSA nor the OEM part
numbers carry a digit.

**A whole family can live behind one bandwidth field.** The O-band xWDM parts are eight part
numbers differing only in their channel number, sharing every other parameter. Four of the eight
channels sit exactly on the LAN-WDM lanes the LR4 modules use; the other four fall midway between
them. A link needs two modules of the same channel, and a multi-channel system needs one part
number per channel plus a passive multiplexer — none of which the part number hints at beyond the
three digits.

A third correction, 2026-09-18: the family is not eight parts, and it is not nine either.
`Q28SSL083E025CGP` (channel 83, 1301.18 nm) and `Q28SSL093E025CGP` (channel 93, 1305.72 nm) are both
sold, both have product pages, and the datasheet linked from those pages lists neither — its ordering
table enumerates eight channels 400 GHz apart and these two sit on skipped 200 GHz slots, each the
midpoint of the catalogue channels either side. The three-digit bandwidth field takes them without
trouble, `083` and `093` decoding exactly as `081` and `091` do, so the scheme accommodated channels
the datasheet does not. **An ordering table is not a catalogue.** The hosted document identifiers say
as much: the eight catalogue channels carry 13975 to 13982 in channel order and these two carry 13983
and 13984, appended afterwards. Five further 200 GHz slots in the same span are unoccupied by anything
seen here, near 1296.68, 1298.92, 1303.44, 1307.99 and 1310.29 nm — arithmetic, not products.

Two corrections to the sentence above, from reading all eight product pages on 2026-09-18. Three of
the other four channels fall midway between LAN-WDM lanes; the fourth, `105` at 1311.43 nm, sits
2.29 nm **above** the highest lane and is outside the grid altogether rather than between two of its
lanes. And the eight parts share every datasheet parameter but not their published compatibility
lists: four name six host vendors, three add Infinera, one adds Arista. The part number encodes the
channel and nothing about which hosts the module is coded for.

The distance field is read against the medium field: `010` is 100 m on multimode
and 10 km on single-mode. The two SR4/SWDM4 parts and the two 10 km single-mode
parts all carry `010` and mean different things by it.
