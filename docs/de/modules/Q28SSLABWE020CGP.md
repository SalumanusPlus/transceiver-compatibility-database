# Q28SSLABWE020CGP - GBC Photonics QSFP28 100G-LR1-20

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 BiDi TX: 1271nm 20km LC SINGLE RATE 100GbE Single Mode EML+PIN

- Quelle: [`data/modules/Q28SSLABWE020CGP.json`](../../../data/modules/Q28SSLABWE020CGP.json)
- Datenblatt: [v.240426.02L](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-bidi-tx-1290nm-20km-lc-single-14292-100000-33411.pdf) (retrieved 2026-09-17)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / 100G-LR1-20 lambda MSA; SFF-8679 hardware; SFF-8636 management; SFF-8661 |
| Standard | 100G-LR1-20 |
| Lanes x rate | 1 x 106.25 Gb/s (PAM4) |
| Transmitter / receiver | EML / PIN |
| Product page conflict | transmit wavelength — page says 1290 nm, datasheet says 1271 nm; the datasheet is followed |
| Product page conflict | operating case temperature — page says -5 to 75 C, datasheet says 0 to 70 C; the datasheet is followed |
| BiDi | side A · TX 1271.0 nm · RX 1331.0 nm · pairs with Q28SSLBBWE020CGP |
| Fiber / reach | SMF 9/125 um / SMF 20000 m |
| Connector | LC simplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.13, typ 3.3, max 3.47 V |
| Power draw max | 4.5 W |
| Wavelength tx | min 1264.5, typ 1271.0, max 1277.5 nm |
| Wavelength rx | min 1324.5, typ 1331.0, max 1337.5 nm |
| TX launch_power_avg_dbm | min -0.2, max 6.6 |
| TX launch_power_oma_dbm_min_tdecq_lt_1_4 | 2.8 |
| TX launch_power_oma_dbm_min_tdecq_1_4_to_max | 1.4 + TDECQ |
| TX launch_power_oma_dbm_max | 6.8 |
| TX oma_note | Two-part minimum, flat at 2.8 dBm while TDECQ stays under 1.4 dB and sloped as 1.4 plus TDECQ above it. |
| TX extinction_ratio_db_min | 3.5 |
| TX extinction_ratio_unit_note | Printed as dB here, correctly. The later 40 km datasheet, v.240802.01L, prints the same quantity as dBm — the unit error was introduced in the newer revision, not inherited from this one. |
| TX center_wavelength_nm | min 1264.5, typ 1271.0, max 1277.5 |
| TX tdecq_db_max | 3.6 |
| TX tecq_db_max | 3.4 |
| TX rin_17_1_oma_db_hz_max | -136 |
| TX optical_return_loss_tolerance_db_max | 15.6 |
| TX power_at_tx_disable_dbm_max | -15 |
| TX note | Datasheet note 1: Class 1 laser safety per FDA/CDRH and EN (IEC) 60825. The table heading is printed 'Transmiter'. |
| RX center_wavelength_nm | min 1324.5, typ 1331.0, max 1337.5 |
| RX sensitivity_oma_dbm_max_tecq_lt_1_4 | -7.6 |
| RX sensitivity_oma_dbm_max_tecq_1_4_to_3_6 | -9 + TECQ |
| RX receive_power_oma_dbm_max | 6.8 |
| RX overload_avg_dbm | 6.6 |
| RX overload_note | Printed in the Typical column. An overload threshold is a limit, not a typical value; transcribed as printed. |
| RX damage_threshold_dbm_min | 7.6 |
| RX damage_threshold_note | Datasheet note 2: a survival figure — the receiver need not operate correctly at that input power. |
| RX reflectance_db_max | -26 |
| RX los_assert_dbm_min | -18 |
| RX los_deassert_dbm_max | -12 |
| RX los_hysteresis_db_min | 0.5 |
| RX note | Datasheet note 1: measured with a PRBS31Q pattern at 53.125 GBd, BER < 2.4E-4. No average-power sensitivity is given, unlike the 40 km BiDi part, so only an OMA budget can be formed. |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_db | 10.4 | tx.launch_power_oma_dbm_min_tdecq_lt_1_4 - rx.sensitivity_oma_dbm_max_tecq_lt_1_4 = 2.8 - (-7.6) |
| msa_channel_insertion_loss_db |  | The 100G-LR1-20 MSA specification states the channel insertion loss allowance. No copy is held here, so the figure is left null rather than filled from memory. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-18. Not the GBC Photonics coding register snapshot of 2026-07-03: no register row ids, no lab or field confirmation, so every host row is status=untested. Six entries and not one carries a part number, including the GBC Photonics row — the thinnest list in this dataset. A row without a part number records that some coding exists for that host and nothing about which of its optics the module is meant to replace. Note also that the page carrying this list states two fields wrongly; see product_page_conflict on the module record. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| GBC Photonics | - | ✅ kompatibel | Native coding, factory default. The product page labels this row 'ex. Cisco&Others' but gives no part number. |
| Arista | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Arista part number. |
| Cisco | - | ➖ nicht getestet | Listed with no Cisco part number. |
| Dell | - | ➖ nicht getestet | Listed with no Dell part number. |
| Extreme | - | ➖ nicht getestet | Listed with no Extreme part number. |
| Huawei | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Huawei part number. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100gbase-x-qsfp28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Arista](../hosts/arista.md) | ➖ nicht getestet | 143 | 2963 | - |
| [Cisco](../hosts/cisco.md) | ➖ nicht getestet | 54 | 814 | - |
| [Dell](../hosts/dell.md) | ➖ nicht getestet | 11 | 99 | - |
| [Extreme Networks](../hosts/extreme.md) | ➖ nicht getestet | 34 | 336 | - |
| [Huawei](../hosts/huawei.md) | ➖ nicht getestet | 20 | 192 | - |

## Testprotokolle

-
