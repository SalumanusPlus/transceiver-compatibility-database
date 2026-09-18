# Q28SSLOLQE080CGP - GBC Photonics QSFP28 100G-ZR4

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 ZR4 1310nm 80km LC SINGLE RATE 100GbE Single Mode EML+PIN SOA

- Quelle: [`data/modules/Q28SSLOLQE080CGP.json`](../../../data/modules/Q28SSLOLQE080CGP.json)
- Datenblatt: [v.220916.03H](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-zr4-1310nm-80km-lc-single-rat-14271-100000-22337.pdf) (retrieved 2026-09-18)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / QSFP28 MSA |
| Standard | 100G-ZR4 |
| Lanes x rate | 4 x 25.78125 Gb/s (NRZ) |
| Transmitter / receiver | EML / PIN |
| Optical amplifier | SOA |
| Product page conflict | transmit wavelength — page says Długość fali TX: 1310 nm, datasheet says four LAN-WDM lanes spanning 1294.53 to 1310.19 nm; the datasheet is followed |
| Product page conflict | module type and transmission type — page says Typ modułu: Duplex; Typ transmisji: Duplex, datasheet says LC duplex connector, four LAN-WDM lanes multiplexed; the partly correct is followed |
| Fiber / reach | SMF / SMF 80000 m |
| Connector | LC duplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 5.5 W |
| Wavelength lane0 | min 1294.53, max 1296.59 nm |
| Wavelength lane1 | min 1299.02, max 1301.09 nm |
| Wavelength lane2 | min 1303.54, max 1305.63 nm |
| Wavelength lane3 | min 1308.09, max 1310.19 nm |
| TX signaling_speed_gbps_per_lane | 25.78125 ± 100 ppm |
| TX lane_wavelength_windows_nm | lane0 {'min': 1294.53, 'max': 1296.59}, lane1 {'min': 1299.02, 'max': 1301.09}, lane2 {'min': 1303.54, 'max': 1305.63}, lane3 {'min': 1308.09, 'max': 1310.19} |
| TX smsr_db_min | 30 |
| TX total_avg_launch_power_dbm | min 8.0, max 12.5 |
| TX avg_launch_power_per_lane_dbm | min 2.0, max 6.5 |
| TX launch_power_difference_between_lanes_db_max | 3 |
| TX launch_power_difference_note | The row is headed "Difference in launch power between any two lanes (Average and OMA)" and carries the unit dBm. A difference between two powers is a ratio and belongs in dB. Recorded as 3 dB. |
| TX avg_launch_power_off_transmitter_per_lane_dbm_max | -30 |
| TX extinction_ratio_db_min | 6 |
| TX optical_return_loss_tolerance_db_max | 20 |
| TX reflectance_db_max | -12 |
| TX eye_mask | X1 0.25, X2 0.4, X3 0.45, Y1 0.25, Y2 0.28, Y3 0.4 |
| RX signaling_speed_gbps_per_lane | 25.78125 ± 100 ppm |
| RX lane_wavelength_windows_nm | identical to the transmit table, though labelled Transmit wavelengths |
| RX avg_receive_power_per_lane_dbm | min -28, max -7 |
| RX reflectance_db_max | -26 |
| RX sensitivity_avg_per_lane_dbm_max | -28 |
| RX damage_threshold_per_lane_dbm_min | 6.5 |
| RX los_assert_dbm_min | -40 |
| RX los_deassert_dbm_max | -29 |
| RX los_hysteresis_db_min | 0.5 |
| RX note | Average power throughout — this sheet states no OMA sensitivity and no stressed sensitivity, so the budget below is in average power and is not comparable lane-for-lane with the OMA budgets of the other LAN-WDM modules here. |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| avg_power_link_budget_db | 30.0 | tx.avg_launch_power_per_lane_dbm.min - rx.sensitivity_avg_per_lane_dbm_max = 2.0 - (-28). Identical to the low-power sibling's, from identical figures. Largest budget in this dataset by a wide margin. |
| ieee_channel_insertion_loss_db |  | No IEEE PMD covers this interface, so there is no clause to cite for a channel allowance. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-18. Seven entries, four with real OEM part numbers, and **no native GBC Photonics row**. Not the GBC Photonics coding register snapshot of 2026-07-03, which does not cover this part: no register row ids, no lab or field confirmation, so every row is status=untested. **One thing to read before quoting any of it:** every named part number here is an ER4 or ER4L part, and those are 40 km products. This module is 80 km. Coding is about what the host is told, so a host will inventory this as a 40 km module — see the individual rows. Nothing should be read across from the low-power sibling Q28SSLOLQL080CGP, whose own published list has two rows and names no host part number at all. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| Ciena | - | ➖ nicht getestet | Listed with no Ciena part number. |
| Cisco | QSFP-100G-ER4L-S | ➖ nicht getestet | A real Cisco part number. ER4L is Cisco's 40 km lite product; this module is 80 km, so the host will report a 40 km part. The optics are unaffected and the coding is what was asked for, but reach-based tooling that reads the part number will under-report the link by half. |
| Edgecore | ET7402-ER4 | ➖ nicht getestet | A real Edgecore part number, and an ER4 — 40 km. Same caveat as the Cisco row. |
| Huawei | 02311YXR | ➖ nicht getestet | A real Huawei part number. Huawei numbers carry no reach in the string, so nothing can be read from it either way. |
| Juniper | 740-071175 (QSFP-100G-ER4L) | ➖ nicht getestet | Both Juniper identifiers. ER4L again — Juniper's 40 km product against this module's 80 km. Same caveat as the Cisco row. |
| Nokia | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Nokia part number. |
| UfiSpace | - | ➖ nicht getestet | Listed with no UfiSpace part number. Nokia and UfiSpace appear together here and on the ER8 list, and on no other published list in this dataset — both are transport-oriented vendors, which fits an 80 km part. |

## OEM-Teilenummern: 100G-ZR4 QSFP28

OEM part numbers the GBC 100G ZR4 modules are coded as. **Read the relation field carefully here: not one of these is a ZR4 part.** ZR4 — four LAN-WDM lanes at 80 km with an SOA — has no IEEE PMD and, on the evidence of this list, no OEM part number of its own either. Every entry below is an ER4 or ER4L part, which is the 40 km class, and the GBC modules are coded to present themselves as one. That is a coding statement and not an optical one: the module still does 80 km on a 30 dB budget. What it means in practice is that a host inventories the module as a 40 km part, and any capacity planning or reach validation that reads the part number will under-report the link by half. relation=variant throughout for that reason. All rows are untested: they come from a published product-page list, not from the coding register. **Three GBC modules sit behind this class** and their published lists are disjoint. Q28SSLOLQE080CGP is single rate at 5.5 W and names the four ER4/ER4L parts below. Q28SSLOLQL080CGP is single rate at 4.5 W, differing in position 10, and names no host part number at all. Q28DSLOLQE080CGP is dual rate 100GbE/OTU4 at 5.5 W, differing in position 4, and names Nokia 1AB474800044 and nothing else. **Not one host part number is shared between the three**, although their optics are specified identically. gbc_modules holds only the single-rate 5.5 W part, because coding_status values are evidenced for that module alone.

| Hersteller des Hosts | OEM-Teilenummer | Beziehung | Kodierung | Datenblatt | Anmerkungen |
|---|---|---|---|---|---|
| Cisco | QSFP-100G-ER4L-S | Variante | ➖ nicht getestet | - | Cisco's 40 km ER4 lite part. The GBC module is coded as this and reaches 80 km.; Named on the published list. No register row, no lab or field confirmation. |
| Edgecore | ET7402-ER4 | Variante | ➖ nicht getestet | - | Edgecore's 40 km ER4 part. The GBC module is coded as this and reaches 80 km.; Named on the published list. No register row, no lab or field confirmation. |
| Huawei | 02311YXR | Variante | ➖ nicht getestet | - | Huawei part numbers carry no reach in the string, so the class of the part it names cannot be read from it here.; Named on the published list. No register row, no lab or field confirmation. |
| Juniper | 740-071175 | Variante | ➖ nicht getestet | - | Juniper's orderable number for QSFP-100G-ER4L, the 40 km part; the product page gives both forms. The GBC module is coded as this and reaches 80 km.; Named on the published list. No register row, no lab or field confirmation. |
| Nokia | 1AB474800044 | gleichwertig | · keine Kodierung im Register | - | Nokia part numbers carry no reach or class in the string, so nothing can be read from it either way.; Coded for the dual-rate sibling Q28DSLOLQE080CGP, whose published list names it and nothing else. That module is not in gbc_modules here — the three ZR4 lists share no host part number — so no coding_status is entered: the field records what is evidenced for the module in gbc_modules, and for the single-rate 5.5 W part nothing is. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100gbase-x-qsfp28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Ciena](../hosts/ciena.md) | ➖ nicht getestet | 7 | 70 | - |
| [Cisco](../hosts/cisco.md) | ➖ nicht getestet | 54 | 814 | - |
| [Edgecore](../hosts/edgecore.md) | ➖ nicht getestet | 8 | 82 | - |
| [Huawei](../hosts/huawei.md) | ➖ nicht getestet | 20 | 192 | - |
| [Juniper](../hosts/juniper.md) | ➖ nicht getestet | 86 | 1826 | - |
| [Nokia](../hosts/nokia.md) | ➖ nicht getestet | 8 | 246 | - |
| [UfiSpace](../hosts/ufispace.md) | ➖ nicht getestet | 4 | 67 | - |

## Testprotokolle

-
