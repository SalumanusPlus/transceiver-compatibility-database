# QDDSSLOCQE002CGP - GBC Photonics QSFP-DD 400G-FR4

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP-DD FR4 CWDM (1270/1290/1310/1330nm) 2km LC SINGLE RATE 400GbE Single Mode EML

- Quelle: [`data/modules/QDDSSLOCQE002CGP.json`](../../../data/modules/QDDSSLOCQE002CGP.json)
- Datenblatt: [v.210105.01E](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp-dd-fr4-1310nm-2km-lc-single-rat-2517-100000-22995.pdf) (retrieved 2026-09-18)
- [Produktseite · GBC Photonics](https://gbcphotonics.com/en/qsfp-dd-400g/1652-qsfp-dd-fr4.html)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP-DD / QSFP-DD MSA |
| Standard | 400G-FR4 |
| Lanes x rate | 4 x 106.25 Gb/s (PAM4) |
| Transmitter / receiver | EML / PIN + TIA array |
| Fiber / reach | SMF / SMF 2000 m |
| Connector | LC duplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 10.0 W |
| Wavelength lane0 | min 1264.5, typ 1271.0, max 1277.5 nm |
| Wavelength lane1 | min 1284.5, typ 1291.0, max 1297.5 nm |
| Wavelength lane2 | min 1304.5, typ 1311.0, max 1317.5 nm |
| Wavelength lane3 | min 1324.5, typ 1331.0, max 1337.5 nm |
| TX signaling_speed_gbd_typ | 53.125 |
| TX center_wavelength_lane0_nm | min 1264.5, max 1277.5 |
| TX center_wavelength_lane1_nm | min 1284.5, max 1297.5 |
| TX center_wavelength_lane2_nm | min 1304.5, max 1317.5 |
| TX center_wavelength_lane3_nm | min 1324.5, max 1337.5 |
| TX smsr_db_min | 30 |
| TX total_avg_launch_power_dbm_max | 9.3 |
| TX avg_launch_power_per_lane_dbm | min -3.3, max 3.5 |
| TX oma_outer_per_lane_dbm | min -0.3, max 3.7 |
| TX launch_power_difference_between_lanes_db_max | 4 |
| TX oma_outer_minus_tdecq_dbm_min_er_ge_4_5 | -1.7 |
| TX oma_outer_minus_tdecq_dbm_min_er_lt_4_5 | -1.6 |
| TX tdecq_db_max | 3.4 |
| TX tdecq_minus_10log10_ceq_db_max | 3.4 |
| TX avg_launch_power_off_transmitter_dbm_max | -20 |
| TX extinction_ratio_db_min | 3.5 |
| TX transition_time_ps_max | 17 |
| TX rin_17_1_oma_db_hz_max | -136 |
| TX optical_return_loss_tolerance_db_max | 17.1 |
| TX reflectance_db_max | -26 |
| TX note | Datasheet note 1: the minimum average launch power is informative, not the principal indicator of signal strength. Note 2: the OMAouter minimum must be met even when TDECQ is below 1.4 dB at ER of 4.5 dB or better, or below 1.3 dB at a lower ER. Note 3 defines Ceq from IEEE Std 802.3-2018 clause 121.8.5.3 and, unlike QDDSSLOCQE010CGP, this datasheet carries the row it belongs to. Note 4: reflectance is defined looking into the transmitter. |
| RX signaling_speed_gbd_typ | 53.125 |
| RX center_wavelength_lane0_nm | min 1264.5, max 1277.5 |
| RX center_wavelength_lane1_nm | min 1284.5, max 1297.5 |
| RX center_wavelength_lane2_nm | min 1304.5, max 1317.5 |
| RX center_wavelength_lane3_nm | min 1324.5, max 1337.5 |
| RX damage_threshold_per_lane_dbm_min | 4.5 |
| RX avg_receive_power_per_lane_dbm | min -7.3, max 3.5 |
| RX receive_power_oma_outer_per_lane_dbm_max | 3.7 |
| RX receive_power_difference_between_lanes_db_max | 4.1 |
| RX reflectance_db_max | -26 |
| RX sensitivity_oma_outer_per_lane_dbm_max | max(-4.6, SECQ - 6.0) |
| RX stressed_sensitivity_oma_outer_per_lane_dbm_max | -2.6 |
| RX stressed_test_conditions | secq_db_typ 3.4, secq_minus_10log10_ceq_db_max 3.4, aggressor_oma_outer_dbm_typ 1.5 |
| RX los_assert_dbm_min | -15 |
| RX los_deassert_dbm_max | -9.5 |
| RX los_hysteresis_db_min | 0.5 |
| RX note | Datasheet note 4: the sensitivity is informative and defined for a transmitter with SECQ up to 3.4 dB, so it bounds what is available rather than giving design margin. Note 3 is truncated in the document — it reads 'Ce Measured with conformance test signal at TP3 for the BER specified in IEEE Std 802.3-2018 clause.' with no clause number and a stray fragment at the front. The BER reference is therefore incomplete as printed. |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_db | 4.3 | tx.oma_outer_per_lane_dbm.min - the -4.6 dBm branch of rx.sensitivity_oma_outer_per_lane_dbm_max = -0.3 - (-4.6) |
| stressed_oma_link_budget_db | 2.3 | tx.oma_outer_per_lane_dbm.min - rx.stressed_sensitivity_oma_outer_per_lane_dbm_max = -0.3 - (-2.6) |
| msa_channel_insertion_loss_db |  | The 100G Lambda MSA 400G-FR4 specification states the channel insertion loss allowance. No copy is held here, so the figure is left null rather than filled from memory. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-18 and held since then pending this record. Not the GBC Photonics coding register snapshot of 2026-07-03: no register row ids, no lab or field confirmation, so every host row is status=untested. Six entries, four of which carry a part number. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| GBC Photonics | QDDSSLOCQE002CGP | ✅ kompatibel | Native coding, factory default, carrying the module's own part number. |
| Ciena | 160-9600-900 | ➖ nicht getestet |  |
| Cisco | QDD-400G-FR4-S | ➖ nicht getestet |  |
| Huawei | - | ➖ nicht getestet | Listed as a generic 400G QSFP-DD port with no separate Huawei part number. |
| Infinera | ZXS-QDF4ZZZZ-00 | ➖ nicht getestet | Third Infinera part in this dataset differing by one character in the same position: ZXS-QDD4ZZZZ-00 for DR4, ZXS-QDL4ZZZZ-00 for the 10 km CWDM part, ZXS-QDF4ZZZZ-00 here. D, L and F for DR4, LR4 and FR4. Care on an order form. |
| Juniper | 740-085349 (QDD-400G-FR4) | ➖ nicht getestet | One catalogue number below the Juniper DR4 part, 740-085351 (QDD-400G-DR4), listed against QDDSSMOBQE0-5CGP. |

## OEM-Teilenummern: 400G-FR4 QSFP-DD

OEM part numbers marketed for 400G FR4 in QSFP-DD: four CWDM lanes multiplexed onto one duplex LC pair, 2 km. Do not confuse with the 4xFR1 parts, which reach the same 2 km on an MPO-12 with one wavelength on each of four fibre pairs and do not interoperate with these. Huawei appears in the register with no part number of its own.

| Hersteller des Hosts | OEM-Teilenummer | Beziehung | Kodierung | Datenblatt | Anmerkungen |
|---|---|---|---|---|---|
| Ciena | 160-9600-900 | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Cisco | QDD-400G-FR4-S | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Infinera | ZXS-QDF4ZZZZ-00 | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Juniper | 740-085349 (QDD-400G-FR4) | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 400gbase-x-qsfpdd ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Ciena](../hosts/ciena-qsfpdd.md) | ➖ nicht getestet | 8 | 94 | - |
| [Cisco](../hosts/cisco-qsfpdd.md) | ➖ nicht getestet | 18 | 337 | - |
| [Juniper](../hosts/juniper-qsfpdd.md) | ➖ nicht getestet | 32 | 764 | - |

## Testprotokolle

-
