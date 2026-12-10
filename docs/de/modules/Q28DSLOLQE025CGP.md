# Q28DSLOLQE025CGP - GBC Photonics QSFP28 100GBASE-eLR4 / OTU4 4I1-9D1F

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 eLR4 1310nm 25km LC DUAL RATE 100GbE/OTU4 Single Mode EML+PIN

- Quelle: [`data/modules/Q28DSLOLQE025CGP.json`](../../../data/modules/Q28DSLOLQE025CGP.json)
- Datenblatt: [v.200917.01E](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-elr4-1310nm-25km-lc-dual-rate-2332-100000-22334.pdf) (retrieved 2026-09-18)
- Product page: https://gbcphotonics.com/en/qsfp28-100g/1505-qsfp28-elr4.html

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / QSFP28 MSA |
| Standard | 100GBASE-eLR4 / OTU4 4I1-9D1F |
| Lanes x rate | 4 x 25.78 Gb/s (NRZ) |
| Transmitter / receiver | EML / PIN + TIA array |
| Product page conflict | transmit wavelength — page says Długość fali TX: 1310 nm, datasheet says four LAN-WDM lanes at 1295.56, 1300.05, 1304.58 and 1309.14 nm; the datasheet is followed |
| Product page conflict | module type and transmission type — page says Typ modułu: Duplex; Typ transmisji: Duplex, datasheet says duplex LC receptacles, four LAN-WDM lanes multiplexed; the partly correct is followed |
| Rates | 100GBASE-eLR4 103.0 Gb/s · OTU4 4I1-9D1F 111.8 Gb/s with FEC |
| Fiber / reach | SMF / SMF 25000 m |
| Connector | LC duplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 4.5 W |
| Wavelength lane0 | min 1294.53, typ 1295.56, max 1296.59 nm |
| Wavelength lane1 | min 1299.02, typ 1300.05, max 1301.09 nm |
| Wavelength lane2 | min 1303.54, typ 1304.58, max 1305.63 nm |
| Wavelength lane3 | min 1308.09, typ 1309.14, max 1310.19 nm |
| 100GBASE-eLR4 TX signaling_speed_gbps_per_lane | 25.78 ± 100 ppm |
| 100GBASE-eLR4 TX lane_center_wavelengths_nm | lane0 {'min': 1294.53, 'typ': 1295.56, 'max': 1296.59}, lane1 {'min': 1299.02, 'typ': 1300.05, 'max': 1301.09}, lane2 {'min': 1303.54, 'typ': 1304.58, 'max': 1305.63}, lane3 {'min': 1308.09, 'typ': 1309.14, 'max': 1310.19} |
| 100GBASE-eLR4 TX total_avg_output_power_dbm_max | 10.5 |
| 100GBASE-eLR4 TX avg_launch_power_per_lane_dbm | min -2.5, max 4.5 |
| 100GBASE-eLR4 TX avg_launch_power_off_transmitter_per_lane_dbm_max | -30 |
| 100GBASE-eLR4 TX oma_per_lane_dbm | min -1.3, max 4.5 |
| 100GBASE-eLR4 TX optical_return_loss_tolerance_db_max | 20 |
| 100GBASE-eLR4 TX extinction_ratio_db_min | 4 |
| 100GBASE-eLR4 TX eye_mask | X1 0.25, X2 0.4, X3 0.45, Y1 0.25, Y2 0.28, Y3 0.4 |
| 100GBASE-eLR4 TX note | This table states no SMSR. The OTU4 table on the next page does, at 30 dB minimum. A transmitter does not change its side-mode suppression with the framing, so the omission is on the Ethernet table rather than a real difference. |
| 100GBASE-eLR4 RX signaling_speed_gbps_per_lane | 25.78 ± 100 ppm |
| 100GBASE-eLR4 RX damage_threshold_per_lane_dbm_min | 5.5 |
| 100GBASE-eLR4 RX avg_receive_power_per_lane_dbm | min -14.5, max 4.5 |
| 100GBASE-eLR4 RX sensitivity_oma_per_lane_dbm_max | -12.5 |
| 100GBASE-eLR4 RX stressed_sensitivity_oma_per_lane_dbm_max | -10.0 |
| 100GBASE-eLR4 RX optical_return_loss_db_max | -26 |
| 100GBASE-eLR4 RX los_assert_dbm_min | -25 |
| 100GBASE-eLR4 RX los_deassert_dbm_max | -13 |
| 100GBASE-eLR4 RX los_hysteresis_db_min | 0.5 |
| 100GBASE-eLR4 RX stressed_test_conditions | vecp_db_typ 2.5, j2_jitter_ui_typ 0.33, j4_jitter_ui_typ 0.48, srs_eye_mask {'X1': 0.39, 'X2': 0.5, 'X3': 0.5, 'Y1': 0.39, 'Y2': 0.39, 'Y3': 0.4} |
| OTU4 4I1-9D1F TX signaling_speed_gbps_per_lane | 27.95 ± 20 ppm |
| OTU4 4I1-9D1F TX lane_center_wavelengths_nm | identical to the Ethernet table |
| OTU4 4I1-9D1F TX total_avg_output_power_dbm_max | 10.5 |
| OTU4 4I1-9D1F TX avg_launch_power_per_lane_dbm | min -2.5, max 4.5 |
| OTU4 4I1-9D1F TX max_channel_power_difference_db_max | 5 |
| OTU4 4I1-9D1F TX smsr_db_min | 30 |
| OTU4 4I1-9D1F TX optical_return_loss_tolerance_db_max | 20 |
| OTU4 4I1-9D1F TX extinction_ratio_db_min | 7 |
| OTU4 4I1-9D1F TX extinction_ratio_note | 7 dB against the Ethernet table's 4 dB. The same transmitter has to hold a 3 dB tighter extinction ratio to be compliant in OTU4 framing — the one parameter where the two modes make materially different demands. |
| OTU4 4I1-9D1F TX eye_mask | X1 0.25, X2 0.4, X3 0.45, Y1 0.25, Y2 0.28, Y3 0.4 |
| OTU4 4I1-9D1F RX signaling_speed_gbps_per_lane | 27.95 ± 20 ppm |
| OTU4 4I1-9D1F RX damage_threshold_per_lane_dbm_min | 5.5 |
| OTU4 4I1-9D1F RX avg_receive_power_per_lane_dbm | min -14.5, max 4.5 |
| OTU4 4I1-9D1F RX sensitivity_per_lane_dbm_max | -10.3 |
| OTU4 4I1-9D1F RX sensitivity_note | Printed without the word OMA, unlike the Ethernet table's row. Average power, and the only sensitivity this mode states — there is no stressed figure. |
| OTU4 4I1-9D1F RX max_channel_power_difference_db_max | 5.5 |
| OTU4 4I1-9D1F RX max_optical_path_penalty_db_max | 1.5 |
| OTU4 4I1-9D1F RX optical_return_loss_db_max | -26 |
| OTU4 4I1-9D1F RX los_assert_dbm_min | -25 |
| OTU4 4I1-9D1F RX los_deassert_dbm_max | -13 |
| OTU4 4I1-9D1F RX los_hysteresis_db_min | 0.5 |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_ethernet_db | 11.2 | modes['100GBASE-eLR4'].tx.oma_per_lane_dbm.min - modes['100GBASE-eLR4'].rx.sensitivity_oma_per_lane_dbm_max = -1.3 - (-12.5) |
| stressed_oma_link_budget_ethernet_db | 8.7 | modes['100GBASE-eLR4'].tx.oma_per_lane_dbm.min - modes['100GBASE-eLR4'].rx.stressed_sensitivity_oma_per_lane_dbm_max = -1.3 - (-10.0). This is the figure that has to cover 25 km. |
| avg_power_link_budget_otu4_db | 7.8 | modes['OTU4 4I1-9D1F'].tx.avg_launch_power_per_lane_dbm.min - modes['OTU4 4I1-9D1F'].rx.sensitivity_per_lane_dbm_max = -2.5 - (-10.3). Average power, not OMA. Identical to the 10 km sibling's OTU4 budget, from identical figures. |
| ieee_channel_insertion_loss_db |  | No IEEE PMD covers a 25 km four-lane LAN-WDM interface, so there is no clause to cite for a channel allowance. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-18. Two entries, and **no native GBC Photonics row** — the third list in this dataset with hosts and no manufacturer row, after O-band channels 83 and 93 and the ER8. Not the GBC Photonics coding register snapshot of 2026-07-03, which does not cover this part: no register row ids, no lab or field confirmation, so both rows are status=untested. Nothing should be read across from the 10 km dual-rate sibling Q28DSLOLQE010CGP or from either LR4 module; those are different parts with their own coding. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| Juniper | 740-061409 (JNP-QSFP-100G-LR4) | ➖ nicht getestet | Both Juniper identifiers. **Worth reading carefully before quoting:** the Juniper part this module is coded as is an LR4 part, and LR4 is Juniper's 10 km product. This module is a 25 km eLR4. Coding is about what the host is told, not about what the optics do, so a host will inventory this as a 10 km LR4 and any reach-based tooling or capacity planning that reads the part number will under-report the link. The optics are unaffected. Note also the adjacency in Juniper's numbering: 740-061408 is JNP-QSFP-100G-CWDM, which appears against the CWDM4 module in this dataset, and 740-061409 is the LR4 one here. |
| PacketLight | - | ➖ nicht getestet | Listed with no PacketLight part number. PacketLight is an OTN transport vendor, which fits a dual-rate part sold for OTU4 as much as for Ethernet — and it is the only vendor on this short list that is not a router vendor. It also appears on the LR4 DML module's published list and nowhere else in this dataset. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100gbase-x-qsfp28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Juniper](../hosts/juniper.md) | ➖ nicht getestet | 86 | 1826 | - |

## Testprotokolle

-
