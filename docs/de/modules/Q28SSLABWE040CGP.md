# Q28SSLABWE040CGP - GBC Photonics QSFP28 100G-ER1-40

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 BiDi TX: 1309nm 40km LC SINGLE RATE 100GbE Single Mode EML+APD

- Quelle: [`data/modules/Q28SSLABWE040CGP.json`](../../../data/modules/Q28SSLABWE040CGP.json)
- Datenblatt: [v.240802.01L](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-q28sslabwe040cgp-qsfp28-bidi-tx-1309nm-40km-lc-sing-14300-100001-33433.pdf) (retrieved 2026-09-17)
- Product page: https://gbcphotonics.com/en/qsfp28-100g/2165-qsfp28-bidi.html

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / 100G-ER1-40 MSA; SFF-8679 hardware; SFF-8636 management; SFF-8661 |
| Standard | 100G-ER1-40 |
| Lanes x rate | 1 x 106.25 Gb/s (PAM4) |
| Transmitter / receiver | EML / APD |
| BiDi | side A · TX 1309.14 nm · RX 1304.58 nm · pairs with Q28SSLBBWE040CGP |
| Fiber / reach | SMF 9/125 um / SMF 40000 m |
| Connector | LC simplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.13, typ 3.3, max 3.47 V |
| Power draw max | 4.5 W |
| Wavelength tx | min 1308.61, typ 1309.14, max 1309.66 nm |
| Wavelength rx | min 1304.06, typ 1304.58, max 1305.1 nm |
| TX launch_power_avg_dbm | min 1.7, max 7.1 |
| TX launch_power_oma_dbm_min_tdecq_lt_1_4 | 4.7 |
| TX launch_power_oma_dbm_min_tdecq_1_4_to_max | 3.3 + TDECQ |
| TX launch_power_oma_dbm_max | 7.9 |
| TX oma_note | Two-part minimum, flat at 4.7 dBm while TDECQ stays under 1.4 dB and sloped as 3.3 plus TDECQ above it, up to the 3.9 dB TDECQ limit. |
| TX extinction_ratio_db_min | 5 |
| TX extinction_ratio_unit_note | The table prints the unit for extinction ratio as dBm. Extinction ratio is a ratio and its unit is dB. Transcribed here as dB with the error noted. |
| TX center_wavelength_nm | min 1308.61, typ 1309.14, max 1309.66 |
| TX tdecq_db_max | 3.9 |
| TX rin_15_oma_db_hz_max | -136 |
| TX optical_return_loss_tolerance_db_max | 15 |
| TX power_at_tx_disable_dbm_max | -15 |
| TX note | Datasheet note 1: Class 1 laser safety per FDA/CDRH and EN (IEC) 60825. |
| RX center_wavelength_nm | min 1304.06, typ 1304.58, max 1305.1 |
| RX receive_power_avg_dbm | min -16.0, max -3.4 |
| RX sensitivity_oma_dbm_max_tecq_lt_1_4 | -13.8 |
| RX sensitivity_oma_dbm_max_tecq_1_4_to_3_9 | -15.2 + TECQ |
| RX sensitivity_avg_dbm_max_tecq_lt_1_4 | -14.0 |
| RX sensitivity_avg_dbm_max_tecq_1_4_to_3_9 | -15.4 + TECQ |
| RX reflectance_db_max | -26 |
| RX los_assert_dbm_min | -24 |
| RX los_deassert_dbm_max | -16 |
| RX los_hysteresis_db_min | 0.5 |
| RX note | Sensitivities mirror the transmitter: flat below a 1.4 dB penalty, sloped above it, in both OMA and average power. Remark 1: measured with a PRBS31Q pattern at 53.125 GBd, BER < 2.4E-4. The stated minimum receive power, -16.0 dBm, sits 2 dB below the stated average-power sensitivity of -14.0 dBm; the datasheet does not reconcile the two and the lower figure should not be read as a guaranteed operating point. |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_db | 18.5 | tx.launch_power_oma_dbm_min_tdecq_lt_1_4 - rx.sensitivity_oma_dbm_max_tecq_lt_1_4 = 4.7 - (-13.8) |
| avg_power_link_budget_db | 15.7 | tx.launch_power_avg_dbm.min - rx.sensitivity_avg_dbm_max_tecq_lt_1_4 = 1.7 - (-14.0) |
| msa_channel_insertion_loss_db |  | The 100G-ER1-40 MSA specification states the channel insertion loss allowance. No copy is held here, so the figure is left null rather than filled from memory. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-18. Not the GBC Photonics coding register snapshot of 2026-07-03: no register row ids, no lab or field confirmation, so every row is status=untested. Five entries, one of which carries a part number. This is also the first register in this dataset with no GBC Photonics native row at all — every other list here names one, whether with a part number or as N/A. Whether that means no native coding is offered for this part, or simply that the row was omitted, the list does not say. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| Arista | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Arista part number. |
| Dell | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Dell part number. |
| Huawei | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Huawei part number. |
| Juniper | 740-173676 (QSFP-100G-ERBD-U) | ➖ nicht getestet | The only part number on this list, and it carries a side. ERBD reads as extended-reach BiDi, and the -U suffix marks one half of a pair — BiDi parts are sold in halves, as this module is. It is listed against the A-side, so the matching Juniper part for the B-side Q28SSLBBWE040CGP is presumably the other suffix. What U and its counterpart stand for is not stated on the list and is not assumed here; confirm the convention with the manufacturer before ordering a pair. |
| Nokia | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Nokia part number. |

## OEM-Teilenummern: 100G-ER1-40 QSFP28

OEM part numbers listed against the BiDi A-side Q28SSLABWE040CGP: one wavelength each way on a single fibre, 1309.14 nm out and 1304.58 nm in, 40 km, simplex LC. A BiDi link needs one module of each side, so this file covers one half of a pair; the other half is in data/oem-modules/100g-er1-40-bidi-b-side-qsfp28.json. They are separate files because the validator requires every part number here to appear in the register of every module listed in gbc_modules, and the two halves carry disjoint OEM numbers — which is correct, since ordering the wrong half is the mistake this dataset exists to prevent. Arista, Dell, Huawei and Nokia appear in the register with no part number of their own. Do not match these against the 20 km BiDi parts, which work on CWDM.

| Hersteller des Hosts | OEM-Teilenummer | Beziehung | Kodierung | Datenblatt | Anmerkungen |
|---|---|---|---|---|---|
| Juniper | 740-173676 (QSFP-100G-ERBD-U) | gleichwertig | ➖ nicht getestet | - | One half of a BiDi pair, as this module is. Its counterpart is 740-173677 (QSFP-100G-ERBD-D), listed on the product page of the B-side module Q28SSLBBWE040CGP: the next catalogue number, the opposite suffix. Neither vendor states what U and D abbreviate.; Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100gbase-x-qsfp28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Arista](../hosts/arista.md) | ➖ nicht getestet | 143 | 2963 | - |
| [Dell](../hosts/dell.md) | ➖ nicht getestet | 11 | 99 | - |
| [Huawei](../hosts/huawei.md) | ➖ nicht getestet | 20 | 192 | - |
| [Juniper](../hosts/juniper.md) | ➖ nicht getestet | 86 | 1826 | - |
| [Nokia](../hosts/nokia.md) | ➖ nicht getestet | 8 | 246 | - |

## Testprotokolle

-
