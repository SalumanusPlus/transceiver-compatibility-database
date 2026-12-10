# Q28SSLOLQE040CGP - GBC Photonics QSFP28 100G-4WDM-40

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 ER4 4WDM 1310nm 40km LC SINGLE RATE 100GbE Single Mode EML+APD

- Quelle: [`data/modules/Q28SSLOLQE040CGP.json`](../../../data/modules/Q28SSLOLQE040CGP.json)
- Datenblatt: [v.210316.02H](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-er4-4wdm-1310nm-40km-lc-singl-14008-100001-22987.pdf) (retrieved 2026-09-18)
- [Produktseite · GBC Photonics](https://gbcphotonics.com/en/qsfp28-100g/2142-qsfp28-er4.html)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / 4-Wavelength WDM MSA; QSFP28 MSA |
| Standard | 100G-4WDM-40 |
| Lanes x rate | 4 x 25.78125 Gb/s (NRZ) |
| Transmitter / receiver | EML / APD |
| Product page conflict | part number in the native coding row — page says Q28SSLOLQD040CGP in the compatibility list, datasheet says Q28SSLOLQE040CGP; the datasheet is followed |
| Fiber / reach | SMF G.652 / SMF 40000 m |
| Connector | LC duplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 4.5 W |
| Wavelength lane0 | min 1294.53, typ 1295.56, max 1296.59 nm |
| Wavelength lane1 | min 1299.02, typ 1300.05, max 1301.09 nm |
| Wavelength lane2 | min 1303.54, typ 1304.58, max 1305.63 nm |
| Wavelength lane3 | min 1308.09, typ 1309.14, max 1310.19 nm |
| TX signaling_speed_gbps_per_lane | 25.78125 ± 100 ppm |
| TX total_avg_launch_power_dbm_max | 12.5 |
| TX avg_launch_power_per_lane_dbm | min -2.5, max 6.5 |
| TX oma_per_lane_dbm | min 0.5, max 6.5 |
| TX extinction_ratio_db_min | 4.5 |
| TX smsr_db_min | 30 |
| TX oma_minus_tdp_per_lane_dbm_min | -0.5 |
| TX tdp_per_lane_db_max | 3.0 |
| TX reflectance_db_max | -26 |
| TX eye_mask | X1 0.25, X2 0.4, X3 0.45, Y1 0.25, Y2 0.28, Y3 0.4 |
| TX eye_mask_note | Datasheet note 1: hit ratio 5 x 10^-5. The same mask as every other LAN-WDM module here. |
| TX note | Transmitter reflectance is -26 dB, where the 10 km and 20 km LAN-WDM parts give -12 dB. TDP is capped at 3.0 dB against their 2.2 dB, and the extinction ratio minimum rises to 4.5 dB from 4.0. |
| RX signaling_speed_gbps_per_lane | 25.78125 ± 100 ppm |
| RX avg_receive_power_per_lane_dbm | min -20.5, max -3.5 |
| RX receive_power_oma_per_lane_dbm_max | -3.5 |
| RX damage_threshold_per_lane_dbm_min | -2.5 |
| RX sensitivity_oma_per_lane_dbm_max | -18.5 |
| RX stressed_sensitivity_oma_per_lane_dbm_max | -16 |
| RX los_assert_dbm_min | -30 |
| RX los_deassert_dbm_max | -22 |
| RX los_hysteresis_db | 0.5 |
| RX reflectance_db_max | -26 |
| RX vecp_per_lane_db_typ | 2.5 |
| RX j2_jitter_per_lane_ui_typ | 0.33 |
| RX j4_jitter_per_lane_ui_typ | 0.48 |
| RX sensitivity_note | Datasheet note 2: both sensitivities are specified at BER 5E-5 before FEC. |
| RX note | The receiver block heads its wavelength rows 'Transmit wavelengths'. They are the receive wavelengths; the heading is carried over from the transmitter block, exactly as on the 80 km ZR4 datasheet. |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_db | 19.0 | tx.oma_per_lane_dbm.min - rx.sensitivity_oma_per_lane_dbm_max = 0.5 - (-18.5) |
| stressed_oma_link_budget_db | 16.5 | tx.oma_per_lane_dbm.min - rx.stressed_sensitivity_oma_per_lane_dbm_max = 0.5 - (-16) |
| back_to_back_attenuation_db | 1.0 | tx.avg_launch_power_per_lane_dbm.min - rx.avg_receive_power_per_lane_dbm.max = -2.5 - (-3.5). A warning, not a budget. Two of these modules joined directly need at least 1 dB of attenuation at minimum launch and 10 dB at maximum before the receiver will work. Worse than that: the damage threshold is -2.5 dBm, which is this module's own MINIMUM average launch power, so a direct connection sits at the damage limit at its most favourable and above it everywhere else. Attenuate before connecting. Third module in this dataset that must not be plugged into itself, after the O-band xWDM family and the 80 km ZR4. |
| msa_channel_insertion_loss_db |  | The 4-Wavelength WDM MSA states the channel insertion loss allowance for 4WDM-40. No copy is held here, so the figure is left null rather than filled from memory. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-18. Not the GBC Photonics coding register snapshot of 2026-07-03: no register row ids, no lab or field confirmation, so every host row is status=untested. Twelve entries, seven of which carry a part number — the richest published list in this dataset. Note that the native GBC row carries the wrong part number; see product_page_conflict on the module record. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| GBC Photonics | Q28SSLOLQD040CGP | ✅ kompatibel | Native coding, factory default. Transcribed as printed, and as printed it is wrong: the product code and the datasheet both give Q28SSLOLQE040CGP, with E in the laser field, where this row gives D. See product_page_conflict on the module record. |
| Ciena | - | ➖ nicht getestet | Listed with no Ciena part number. |
| Cisco | QSFP-100G-ER4L-S | ➖ nicht getestet |  |
| Cisco | QSFP-100G-ERL-S | ➖ nicht getestet | A second Cisco part alongside the ER4L-S above. The names differ by one character, 4, and the list does not say how the parts differ. |
| Huawei | 02311YXR | ➖ nicht getestet |  |
| Juniper | 740-071175 (QSFP-100G-ER4L) | ➖ nicht getestet |  |
| Juniper | - | ➖ nicht getestet | A second Juniper row, listed as a generic 100G QSFP28 port with no part number, alongside the numbered one above. |
| MikroTik | Q28+31DLC40D | ➖ nicht getestet | MikroTik's own naming carries the reach: 40D against the Q28+31DLC10D listed for the 10 km LR4 module in this dataset. One digit apart for four times the distance. |
| Nokia | 3FE73402AA | ➖ nicht getestet |  |
| Nokia | 3HE11239AA | ➖ nicht getestet | A second Nokia part. The 10 km LR4 module's register lists 3HE10550AA, 3AL82074AA and 3FE73400AA — none of them these two. |
| UfiSpace | - | ➖ nicht getestet | Listed with no UfiSpace part number. |
| Viavi | - | ➖ nicht getestet | Second appearance of a test and measurement manufacturer in this dataset, after the 400G-LR4-10 module. |

## OEM-Teilenummern: 100G-4WDM-40 QSFP28

OEM part numbers listed against the 40 km Q28SSLOLQE040CGP: four LAN-WDM lanes on a duplex LC pair, EML and APD, host FEC required. The class is the 4-Wavelength WDM MSA's 40 km variant, commonly sold as ER4. Do not match these against the 10 km or 20 km LAN-WDM parts in this dataset: the wavelength plan is the same but the reach class, the receiver and the FEC requirement are not. Ciena, UfiSpace, Viavi and a second Juniper row appear in the register with no part number of their own.

| Hersteller des Hosts | OEM-Teilenummer | Beziehung | Kodierung | Datenblatt | Anmerkungen |
|---|---|---|---|---|---|
| Cisco | QSFP-100G-ER4L-S | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Cisco | QSFP-100G-ERL-S | gleichwertig | ➖ nicht getestet | - | Listed alongside QSFP-100G-ER4L-S; the source list does not say how the two differ.; Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Huawei | 02311YXR | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Juniper | 740-071175 (QSFP-100G-ER4L) | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| MikroTik | Q28+31DLC40D | gleichwertig | ➖ nicht getestet | - | MikroTik names the reach in the part: 40D here against 10D for the 10 km LR4.; Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Nokia | 3FE73402AA | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Nokia | 3HE11239AA | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100gbase-x-qsfp28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Ciena](../hosts/ciena.md) | ➖ nicht getestet | 7 | 70 | - |
| [Cisco](../hosts/cisco.md) | ➖ nicht getestet | 54 | 814 | - |
| [Huawei](../hosts/huawei.md) | ➖ nicht getestet | 20 | 192 | - |
| [Juniper](../hosts/juniper.md) | ➖ nicht getestet | 86 | 1826 | - |
| [MikroTik](../hosts/mikrotik.md) | ➖ nicht getestet | 6 | 28 | - |
| [Nokia](../hosts/nokia.md) | ➖ nicht getestet | 8 | 246 | - |
| [UfiSpace](../hosts/ufispace.md) | ➖ nicht getestet | 4 | 67 | - |

## Testprotokolle

-
