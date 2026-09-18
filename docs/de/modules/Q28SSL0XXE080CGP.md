# Q28SSL0XXE080CGP - GBC Photonics QSFP28 100G DWDM 100 GHz

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 DWDM 80km LC SINGLE RATE 100GbE xxch 19x.x0THz 100GHz Single Mode EML

- Quelle: [`data/modules/Q28SSL0XXE080CGP.json`](../../../data/modules/Q28SSL0XXE080CGP.json)
- Datenblatt: [v.230427.02A](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-dwdm-80km-lc-single-rate-100g-14262-100000-33333.pdf) (retrieved 2026-09-18)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / QSFP28 MSA; SFF-8636 |
| Standard | 100G DWDM 100 GHz |
| Lanes x rate | 1 x 103.125 Gb/s (PAM4) |
| Transmitter / receiver | EML / PIN |
| WDM channel | ch None · None nm · fixed |
| Product page conflict | distance — page says Dystans: 80 km, datasheet says the title says 80 km, the feature list says "Up to 100km over SMF (with DCM and EDFA)", and the optical table gives a 6.0 dB budget and ±30 ps/nm of dispersion tolerance; the datasheet, read whole is followed |
| Product page conflict | transmit wavelength — page says Długość fali TX: 100 GHz DWDM nm, datasheet says See Ordering Information; the ordering table carries only the template row; the neither source states a wavelength is followed |
| Fiber / reach | SMF / SMF 80000 m |
| Connector | LC duplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.47 V |
| Power draw max | 5.5 W |
| Wavelength tx | stability_nm 0.1, note Channel centre not published — see wdm_channel. Stability is ±0.1 nm about whatever channel is ordered. nm |
| Wavelength rx | min 1527, max 1567 nm |
| TX central_wavelength | See Ordering Information (template row only) |
| TX central_wavelength_stability_nm | 0.1 |
| TX avg_output_power_dbm | min -2, typ -0.5, max 2 |
| TX avg_output_power_note | Note 5: specified at beginning of life over the operating temperature with clean fibre connectors. |
| TX extinction_ratio_outer_db_min | 6 |
| TX avg_output_power_tx_off_dbm_max | -30 |
| TX reflectance_db_max | -26 |
| TX tdecq_db_max |  |
| TX tdecq_note | No TDECQ row on this datasheet, where the O-band xWDM family gives 3.6 dB. A PAM4 transmitter with no published eye-closure penalty cannot be assessed against a stressed receiver. |
| RX operating_wavelength_nm | min 1527, max 1567 |
| RX sensitivity_avg_power_dbm | typ -9, max -8 |
| RX sensitivity_note | Notes 2 and 5: for a post-FEC BER below 1E-15 with the integrated FEC, without dispersion and without noise load, at beginning of life over the operating temperature. The -8 dBm maximum is the guaranteed figure and is used in derived; the -9 dBm typical is not. |
| RX overload_avg_power_dbm_min | 4 |
| RX damage_threshold_dbm_min | 4 |
| RX damage_threshold_note | Equal to the overload figure on this table, and contradicted by the 5 dBm in the absolute maximum table. See absolute_maximum.note. |
| RX sensitivity_at_osnr_32db_avg_power_dbm_max | -7 |
| RX sensitivity_at_osnr_note | Note 3: for a post-FEC BER below 1E-15 with the integrated FEC, without dispersion, at an OSNR of 32 dB in 0.1 nm, at beginning of life. A 100 GHz DWDM filter of adequate bandwidth must be used to remove out-of-band noise for this test. The 1 dB penalty between this and the noiseless -8 dBm is the cost of running on an amplified line. |
| RX dispersion_tolerance_ps_nm | min -30, max 30 |
| RX dispersion_tolerance_note | Note 4: defined as the dispersion causing an Rx OSNR penalty of less than 2 dB against no dispersion, at -6 dBm receive power with a PRBS15 signal at 2E-3 BER, at beginning of life, again with a 100 GHz filter. See derived.reach_reality_note — this is the number that decides what the module can actually span. |
| RX reflectance_db_max | -26 |
| RX los_assert_dbm_min | -15 |
| RX los_deassert_dbm_max | -10.5 |
| RX los_hysteresis_db_typ | 1 |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| avg_power_link_budget_db | 6.0 | tx.avg_output_power_dbm.min - rx.sensitivity_avg_power_dbm.max = -2 - (-8). Average power, against the guaranteed maximum sensitivity rather than the -9 dBm typical. |
| avg_power_link_budget_at_osnr_32_db | 5.0 | tx.avg_output_power_dbm.min - rx.sensitivity_at_osnr_32db_avg_power_dbm_max = -2 - (-7). This is the figure to use on an amplified line, where 32 dB OSNR is a realistic assumption; the 6.0 dB above assumes no noise load at all. |
| msa_channel_insertion_loss_db |  | No MSA or standard covers this interface, so there is no document to cite for a channel allowance and nothing is filled in. The 6.0 dB above has to carry the multiplexer and demultiplexer as well as the fibre, which is a large part of why it does not go far. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: No coding data is held for this module. The product page carries a Kompatybilność heading and the text supplied on 2026-09-18 ends immediately after it, with no rows beneath. That is not enough to call the list empty. QDDSSMOBQE002CGP is typed vendor-published-list with no records because its emptiness was confirmed separately by the page owner; here there is one reading, and a heading at the very end of a supplied extract cannot be told apart from an extract that stopped there. The register is therefore typed none-supplied rather than asserting a published empty list, and it should be upgraded once the page is checked. Either way no coding can be quoted for this part today. Note also that this is a template part number with the channel chosen at order time, so a coding list would have to apply across every channel; whether GBC codes per channel or per family is not stated anywhere either. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|

## Host-Modelle mit passenden Ports

Models whose device-type definition lists QSFP28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|

## Testprotokolle

-
