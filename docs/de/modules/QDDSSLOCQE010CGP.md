# QDDSSLOCQE010CGP - GBC Photonics QSFP-DD 400G-LR4-10

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP-DD LR4 1310nm 10km LC SINGLE RATE 400GbE Single Mode EML

- Quelle: [`data/modules/QDDSSLOCQE010CGP.json`](../../../data/modules/QDDSSLOCQE010CGP.json)
- Datenblatt: [v.230320.02E](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp-dd-lr4-1310nm-10km-lc-single-ra-14251-100000-22993.pdf) (retrieved 2026-09-17)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP-DD / 400G-LR4-10 Technical Specification Rev 1.0; QSFP-DD MSA |
| Standard | 400G-LR4-10 |
| Lanes x rate | 4 x 106.25 Gb/s (PAM4) |
| Transmitter / receiver | EML / PIN + TIA array |
| Fiber / reach | SMF / SMF 10000 m |
| Connector | LC duplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 10.0 W |
| Wavelength lane1 | min 1264.5, typ 1271.0, max 1277.5 nm |
| Wavelength lane2 | min 1284.5, typ 1291.0, max 1297.5 nm |
| Wavelength lane3 | min 1304.5, typ 1311.0, max 1317.5 nm |
| Wavelength lane4 | min 1324.5, typ 1331.0, max 1337.5 nm |
| TX signaling_speed_gbps_typ | 106.25 |
| TX center_wavelength_lane1_nm | min 1264.5, max 1277.5 |
| TX center_wavelength_lane2_nm | min 1284.5, max 1297.5 |
| TX center_wavelength_lane3_nm | min 1304.5, max 1317.5 |
| TX center_wavelength_lane4_nm | min 1324.5, max 1337.5 |
| TX smsr_db_min | 30 |
| TX extinction_ratio_db_min | 3.5 |
| TX total_avg_launch_power_dbm_max | 11.1 |
| TX avg_launch_power_per_lane_dbm | min -2.7, max 5.1 |
| TX oma_outer_per_lane_dbm_min_tdecq_lt_1_4 | 0.3 |
| TX oma_outer_per_lane_dbm_min_tdecq_1_4_to_3_9 | TDECQ - 1.1 |
| TX oma_outer_per_lane_dbm_max | 4.4 |
| TX oma_note | The transmitter minimum is a two-part specification: a flat 0.3 dBm while TDECQ stays under 1.4 dB, then sloped as TDECQ minus 1.1 dB up to the 3.9 dB TDECQ limit. A single minimum launch figure does not describe this transmitter. |
| TX launch_power_difference_between_lanes_db_max | 4 |
| TX tdecq_db_max | 3.9 |
| TX tecq_db_max | 3.9 |
| TX tdecq_minus_tecq_db_max | 2.5 |
| TX rin_15_6_oma_db_hz_max | -136 |
| TX avg_launch_power_off_transmitter_dbm_max | -16 |
| TX optical_return_loss_tolerance_db_max | 15.6 |
| TX reflectance_db_max | -26 |
| TX transition_time_ps_max | 17 |
| TX overshoot_undershoot_pct_max | 25 |
| TX note | Datasheet note 1: the minimum average launch power is informative and not the principal indicator of signal strength. Note 2 defines Ceq, a coefficient from IEEE Std 802.3-2018 clause 121.8.5.3 for reference equalizer noise enhancement — but it is attached to the OMA row, which is expressed in TDECQ, and Ceq appears nowhere in the table. The note is orphaned here. Explained in release 0.17.0: the parallel-optics QDDSSMOBQE002CGP carries the same note together with the two rows it belongs to, TDECQ minus 10log10(Ceq) and SECQ minus 10log10(Ceq). The rows were dropped from this datasheet and the note was left behind — an editing loss, not a gap in the specification. The 100G-LR1 module in this dataset has a separate orphaned note of its own, unrelated to Ceq. |
| RX signaling_speed_gbps_typ | 106.25 |
| RX center_wavelength_lane1_nm | min 1264.5, max 1277.5 |
| RX center_wavelength_lane2_nm | min 1284.5, max 1297.5 |
| RX center_wavelength_lane3_nm | min 1304.5, max 1317.5 |
| RX center_wavelength_lane4_nm | min 1324.5, max 1337.5 |
| RX damage_threshold_dbm_min | 6.1 |
| RX avg_receive_power_per_lane_dbm | min -9, max 5.1 |
| RX receive_power_oma_outer_per_lane_dbm_max | 4.4 |
| RX receive_power_difference_between_lanes_db_max | 4.3 |
| RX unstressed_sensitivity_oma_per_lane_dbm_max_tecq_lt_1_4 | -6.8 |
| RX unstressed_sensitivity_oma_per_lane_dbm_max_tecq_1_4_to_3_9 | TECQ - 8.2 |
| RX sensitivity_note | Mirrors the transmitter: flat at -6.8 dBm while TECQ stays under 1.4 dB, then sloped as TECQ minus 8.2 dB. Datasheet note 1: measured with a conformance test signal at TP3 for the BER specified in IEEE Std 802.3cd clause 140.1.1. No stressed receiver sensitivity is given. |
| RX los_assert_avg_dbm_min | -15 |
| RX los_deassert_avg_dbm_max | -10 |
| RX los_hysteresis_db_min | 0.5 |
| RX rssi_accuracy_db | min -2, max 2 |
| RX reflectance_db_max | -26 |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_flat_region_db | 7.1 | tx.oma_outer_per_lane_dbm_min_tdecq_lt_1_4 - rx.unstressed_sensitivity_oma_per_lane_dbm_max_tecq_lt_1_4 = 0.3 - (-6.8), valid where TDECQ and TECQ are both below 1.4 dB |
| msa_channel_insertion_loss_db |  | The 400G-LR4-10 Technical Specification Rev 1.0 states the channel insertion loss allowance. No copy of that document is held here, so the figure is left null rather than filled from memory. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: No coding data is held for this module. It arrived with a datasheet and no compatibility list, and it is not in the GBC Photonics coding register snapshot of 2026-07-03 that backs the other six modules here. The record exists because every module needs one and because an empty register is itself a fact worth publishing: nothing is known about which hosts this module has been coded for, including the native GBC coding, which is assumed for the other modules only because their product pages list it. Fill from a register snapshot or a product-page list. Snapshot 2026-09-17.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100GBASE-X QSFP28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|

## Testprotokolle

-
