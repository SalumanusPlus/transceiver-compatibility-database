# Q28SSLOLQE020CGP - GBC Photonics QSFP28 100G-eLR4

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 eLR4 1310nm 20km LC SINGLE RATE 100GbE Single Mode EML+PIN

- Quelle: [`data/modules/Q28SSLOLQE020CGP.json`](../../../data/modules/Q28SSLOLQE020CGP.json)
- Datenblatt: [v.210414.01H](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-elr4-1310nm-20km-lc-single-ra-2513-100000-22991.pdf) (retrieved 2026-09-17)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / QSFP28 MSA |
| Standard | 100G-eLR4 |
| Lanes x rate | 4 x 25.78125 Gb/s (NRZ) |
| Transmitter / receiver | EML / PIN |
| Fiber / reach | SMF G.652 / SMF 20000 m |
| Connector | LC duplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 4.0 W |
| Wavelength lane1 | min 1294.53, typ 1295.56, max 1296.59 nm |
| Wavelength lane2 | min 1299.02, typ 1300.05, max 1301.09 nm |
| Wavelength lane3 | min 1303.54, typ 1304.58, max 1305.63 nm |
| Wavelength lane4 | min 1308.09, typ 1309.14, max 1310.19 nm |
| TX signaling_speed_gbps_per_lane | 25.78125 ± 100 ppm |
| TX total_avg_launch_power_dbm_max | 10.5 |
| TX avg_launch_power_per_lane_dbm | min -4.3, max 4.5 |
| TX oma_per_lane_dbm | min 1.0, max 4.5 |
| TX extinction_ratio_db_min | 4 |
| TX smsr_db_min | 30 |
| TX tdp_per_lane_db_max | 2.2 |
| TX reflectance_db_max | -12 |
| TX eye_mask | X1 0.25, X2 0.4, X3 0.45, Y1 0.25, Y2 0.28, Y3 0.4 |
| TX eye_mask_note | Datasheet note 1: hit ratio 5 x 10^-5. Identical mask to both 10 km LAN-WDM modules. |
| TX note | This table has no 'Launch power in OMA minus TDP' row, which both 10 km LAN-WDM datasheets carry at -2.3 dBm minimum. With TDP capped at the same 2.2 dB and the OMA minimum raised to 1.0 dBm, the equivalent figure would be -1.2 dBm, but the datasheet does not state it and none is recorded here. |
| RX signaling_speed_gbps_per_lane | 25.78125 ± 100 ppm |
| RX avg_receive_power_per_lane_dbm | min -10.6, max 4.5 |
| RX receive_power_oma_per_lane_dbm_max | 4.5 |
| RX channel_power_difference_db_max | 5.5 |
| RX damage_threshold_per_lane_dbm_min | 5.5 |
| RX sensitivity_oma_per_lane_dbm_max | -10.6 |
| RX stressed_sensitivity_oma_per_lane_dbm_max | -6.8 |
| RX los_assert_dbm_min | -26 |
| RX los_deassert_dbm_max | -13 |
| RX los_hysteresis_db_min | 0.5 |
| RX reflectance_db_max | -26 |
| RX vecp_per_lane_db_typ | 1.8 |
| RX j2_jitter_per_lane_ui_typ | 0.3 |
| RX j9_jitter_per_lane_ui_typ | 0.47 |
| RX sensitivity_note | Datasheet note 2: specified at a BER of 10^-12 with PRBS31, error-free and without FEC. The minimum average receive power, -10.6 dBm, equals the sensitivity exactly — the two are consistent here, unlike the 40 km BiDi module where the stated minimum sits 2 dB below the sensitivity printed beside it. |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_db | 11.6 | tx.oma_per_lane_dbm.min - rx.sensitivity_oma_per_lane_dbm_max = 1.0 - (-10.6) |
| stressed_oma_link_budget_db | 7.8 | tx.oma_per_lane_dbm.min - rx.stressed_sensitivity_oma_per_lane_dbm_max = 1.0 - (-6.8) |
| ieee_channel_insertion_loss_db |  | No standard covers a 20 km LR4-style link, so there is no clause to cite and nothing is filled in. IEEE 802.3 Clause 88 states an allowance for 100GBASE-LR4 at 10 km only, and no copy of it is held here either. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: No coding data is held for this module. It arrived with a datasheet and no compatibility list, and it is not in the GBC Photonics coding register snapshot of 2026-07-03. The codings of Q28SSLOLQE010CGP are deliberately not carried across despite the shared wavelength plan: coding identifies a part number to a host, and these are two part numbers. An empty register is published rather than an assumed one. Snapshot 2026-09-17.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100GBASE-X QSFP28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|

## Testprotokolle

-
