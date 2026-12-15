# Q28SSMOBQD002CGP - GBC Photonics QSFP28 100G PSM

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 PSM 1310nm 2km MPO SINGLE RATE 100GbE Single Mode DML+PIN

- Quelle: [`data/modules/Q28SSMOBQD002CGP.json`](../../../data/modules/Q28SSMOBQD002CGP.json)
- Datenblatt: [v.221026.01L](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-psm-1310nm-2km-mpo-single-rat-13999-100001-33373.pdf) (retrieved 2026-09-18)
- Product page: https://gbcphotonics.com/en/qsfp28-100g/2137-qsfp28-psm.html

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / QSFP28 MSA |
| Standard | 100G PSM |
| Lanes x rate | 4 x 25.78125 Gb/s (NRZ) |
| Transmitter / receiver | DML / PIN |
| Product page conflict | module type and transmission type — page says Typ modułu: Duplex; Typ transmisji: Duplex, datasheet says 4 parallel lanes design; MPO connector; the datasheet is followed |
| Product page conflict | transmission method — page says Sposób transmisji: 1310 nm, datasheet says four parallel lanes at one wavelength; the datasheet is followed |
| Fiber / reach | SMF / SMF 2000 m |
| Connector | MPO |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 3.5 W |
| Wavelength per_lane | min 1295, typ 1310, max 1325 nm |
| TX launch_power_per_lane_dbm | min -4, max 2 |
| TX launch_power_note | The row is labelled "Launch Optical Power per lane" with no qualifier — not average, not OMA. Every other four-lane module in this dataset states which. Note 1: measured with a PRBS 2^31-1 pattern at 25.78125 Gb/s against a BER of 5 x 10^-5, marked informative. |
| TX smsr_db_min | 30 |
| TX center_wavelength_nm | min 1295, typ 1310, max 1325 |
| TX extinction_ratio_db_min | 3.5 |
| TX extinction_ratio_note | Carries a superscript 2 pointing at a note that does not exist on the page. |
| TX optical_return_loss_tolerance_db_max | 12 |
| TX avg_output_power_tx_disable_dbm_max | -30 |
| TX eye_mask |  |
| TX eye_mask_note | The row prints "{X1,X2,X3,Y1,Y2,Y3}" — the placeholder, not the values. Recorded null. |
| RX center_wavelength_nm | min 1295, max 1325 |
| RX sensitivity_dbm_max | -12.0 |
| RX sensitivity_note | Unqualified, like the launch power row: not stated as average or OMA. Note 1 applies, so this is a 5 x 10^-5 pre-FEC figure. |
| RX damage_threshold_dbm_min | 3.0 |
| RX overload_dbm |  |
| RX overload_note | No overload or saturation row on the datasheet. |
| RX los_deassert_dbm_max | -12.5 |
| RX los_assert_dbm_min | -24 |
| RX los_hysteresis_db_min | 0.5 |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| link_budget_per_lane_db | 8.0 | tx.launch_power_per_lane_dbm.min - rx.sensitivity_dbm_max = -4 - (-12.0). Per lane, at a 5E-5 pre-FEC BER. |
| msa_channel_insertion_loss_db |  | No MSA is claimed for the optical interface and the 100G PSM4 MSA does not cover 2 km in any case, so there is no document to cite for a channel allowance. The 8.0 dB above has to carry the fibre, both MPO ferrules and any patch panel. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: The product page for this module carries a compatibility section with exactly one line in it: the native GBC Photonics row, and that row reads N/A rather than the module's own part number. Read 2026-09-18. Not the GBC Photonics coding register snapshot of 2026-07-03, which does not cover this part. This is a third state, distinct from both of the others in this dataset. A full list names six or seven host vendors. QDDSSMOBQE002CGP publishes a compatibility section with nothing in it at all, not even a native row — settled in release 0.37.0 as a published empty list. This one publishes the native row and withholds the part number from it. What it tells a buyer is narrow but real: GBC advertises no coding for any named host, and does not even quote a code for its own default. Whether coding exists and is simply not published, the page does not say. A buyer cannot order this part coded for a named host on published information and has to ask. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| GBC Photonics | - | ➖ nicht getestet | Native coding, factory default. The page prints N/A where every filled list in this dataset prints either the module's own part number or, on the older pages, a bare N/A. Status is untested rather than compatible: on the other lists the native row is graded compatible because it names the part it codes for, and this one names nothing. The factory default presumably works — it is the factory default — but nothing published here says so. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists QSFP28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|

## Testprotokolle

-
