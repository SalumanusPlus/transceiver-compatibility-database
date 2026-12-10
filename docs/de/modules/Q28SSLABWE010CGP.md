# Q28SSLABWE010CGP - GBC Photonics QSFP28 100G-LR1

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 BiDi TX: 1270nm 10km LC SINGLE RATE 100GbE Single Mode EML+PIN

- Quelle: [`data/modules/Q28SSLABWE010CGP.json`](../../../data/modules/Q28SSLABWE010CGP.json)
- Datenblatt: [v.221006.01E](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-bidi-tx-1270nm-10km-lc-single-14023-100000-33395.pdf) (retrieved 2026-09-17)
- [Produktseite · GBC Photonics](https://gbcphotonics.com/en/qsfp28-100g/2144-qsfp28-bidi.html)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / 100G Lambda MSA 100G-LR specification; QSFP28 MSA; SFF-8636 Rev 2.10a |
| Standard | 100G-LR1 |
| Lanes x rate | 1 x 106.25 Gb/s (PAM4) |
| Transmitter / receiver | EML / PIN |
| Product page conflict | operating case temperature — page says -5 to 70 C, datasheet says 0 to 70 C recommended; -5 to 75 C absolute maximum; the datasheet is followed |
| BiDi | side A · TX 1271.0 nm · RX 1331.0 nm · pairs with Q28SSLBBWE010CGP |
| Fiber / reach | SMF / SMF 10000 m |
| Connector | LC simplex (BiDi) |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 4.5 W |
| Wavelength tx | min 1264.5, typ 1271.0, max 1277.5 nm |
| Wavelength rx | min 1324.5, typ 1331.0, max 1337.5 nm |
| TX signaling_speed_gbd_typ | 53.125 |
| TX center_wavelength_nm | min 1264.5, typ 1271.0, max 1277.5 |
| TX smsr_db_min | 30 |
| TX extinction_ratio_db_min | 3.5 |
| TX oma_dbm | min 0.7, max 4.7 |
| TX avg_launch_power_dbm | min -1.4, max 4.5 |
| TX oma_outer_minus_tdecq_dbm_min_er_ge_4_5 | -0.7 |
| TX oma_outer_minus_tdecq_dbm_min_er_lt_4_5 | -0.6 |
| TX tdecq_db_max | 3.4 |
| TX launch_power_off_transmitter_per_lane_dbm_max | -30 |
| TX rin_db_hz_max | -136 |
| TX optical_return_loss_tolerance_db_max | 15.6 |
| TX reflectance_db_max | -26 |
| TX note | Datasheet note 1: the minimum average launch power is informative and not the principal indicator of signal strength. Notes 2 and 3 select the OMA-minus-TDECQ limit by extinction ratio, -0.7 dBm at ER of 4.5 dB or better and -0.6 dBm below it — the same two-case construction as Q28SSLOBSE010CGP, and the datasheet ER minimum of 3.5 dB again leaves a compliant module able to fall either side. Note 4 defines transmitter reflectance looking into the transmitter and is attached to the return loss row, as on that module. |
| RX signaling_speed_gbd_typ | 53.125 |
| RX center_wavelength_nm | min 1324.5, typ 1331.0, max 1337.5 |
| RX damage_threshold_dbm_min | 5.5 |
| RX receive_power_oma_outer_dbm_max | 4.7 |
| RX avg_receive_power_dbm | min -7.7, max 4.5 |
| RX sensitivity_oma_outer_dbm_max | MAX(-6.1, SECQ - 7.5) |
| RX sensitivity_note | Printed as a formula, not a number: the sensitivity is the greater of -6.1 dBm and SECQ minus 7.5 dB. Q28SSLOBSE010CGP prints the bare -6.1 dBm for the same quantity, so this datasheet is the more complete of the two. Note 5: specified at 2.4 x 10^-4 BER, pre-FEC. |
| RX stressed_sensitivity_dbm_max | -4.1 |
| RX stressed_sensitivity_note | Q28SSLOBSE010CGP gives no stressed sensitivity at all; this pair does. |
| RX reflectance_db_max | -26 |
| RX los_assert_dbm | min -26, max -12 |
| RX los_deassert_dbm_max | -10 |
| RX los_note | LOS thresholds differ from Q28SSLOBSE010CGP, which asserts at -30 dBm and de-asserts at -15 dBm against -26/-12 and -10 here. The optics are shared; the LOS circuit is not. |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_db | 6.8 | tx.oma_dbm.min - the -6.1 dBm branch of rx.sensitivity_oma_outer_dbm_max = 0.7 - (-6.1). Where SECQ exceeds 1.4 dB the other branch governs and the budget shrinks. |
| stressed_oma_link_budget_db | 4.8 | tx.oma_dbm.min - rx.stressed_sensitivity_dbm_max = 0.7 - (-4.1) |
| msa_channel_insertion_loss_db |  | The 100G Lambda MSA 100G-LR specification states the channel insertion loss allowance. No copy is held here, so the figure is left null rather than filled from memory. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-18. Not the GBC Photonics coding register snapshot of 2026-07-03: no register row ids, no lab or field confirmation, so every host row is status=untested. Four entries, none carrying a part number. The B-side list was read the same day and is identical to this one, vendor for vendor — see pair_coverage_note on the module record, and contrast the 20 km pair, whose halves differ. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| GBC Photonics | - | ✅ kompatibel | Native coding, factory default. The product page labels this row 'ex. Cisco&Others' but gives no part number. |
| Arista | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Arista part number. |
| Cisco | - | ➖ nicht getestet | Listed with no Cisco part number. |
| Huawei | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Huawei part number. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100gbase-x-qsfp28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Arista](../hosts/arista.md) | ➖ nicht getestet | 143 | 2963 | - |
| [Cisco](../hosts/cisco.md) | ➖ nicht getestet | 54 | 814 | - |
| [Huawei](../hosts/huawei.md) | ➖ nicht getestet | 20 | 192 | - |

## Testprotokolle

-
