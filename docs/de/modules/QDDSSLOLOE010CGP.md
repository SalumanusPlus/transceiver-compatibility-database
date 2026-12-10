# QDDSSLOLOE010CGP - GBC Photonics QSFP-DD 400GBASE-LR8

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP-DD LR8 1310nm 10km LC SINGLE RATE 400GbE Single Mode EML

- Quelle: [`data/modules/QDDSSLOLOE010CGP.json`](../../../data/modules/QDDSSLOLOE010CGP.json)
- Datenblatt: [v.210331.01H](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp-dd-lr8-1310nm-10km-lc-single-ra-2515-100000-22999.pdf) (retrieved 2026-09-18)
- [Produktseite · GBC Photonics](https://gbcphotonics.com/en/qsfp-dd-400g/1656-qsfp-dd-lr8.html)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP-DD / QSFP-DD MSA; 400GAUI-8 electrical |
| Standard | 400GBASE-LR8 (IEEE 802.3bs (400GBASE-LR8)) |
| Lanes x rate | 8 x 53.125 Gb/s (PAM4) |
| Transmitter / receiver | EML / not stated |
| Fiber / reach | SMF G.652 / SMF 10000 m |
| Connector | LC duplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 14.5 W |
| Wavelength lane0 | min 1272.55, typ 1273.54, max 1274.54 nm |
| Wavelength lane1 | min 1276.89, typ 1277.89, max 1278.89 nm |
| Wavelength lane2 | min 1281.25, typ 1282.26, max 1283.27 nm |
| Wavelength lane3 | min 1285.65, typ 1286.66, max 1287.68 nm |
| Wavelength lane4 | min 1294.53, typ 1295.56, max 1296.59 nm |
| Wavelength lane5 | min 1299.02, typ 1300.05, max 1301.09 nm |
| Wavelength lane6 | min 1303.54, typ 1304.58, max 1305.63 nm |
| Wavelength lane7 | min 1308.09, typ 1309.14, max 1310.19 nm |
| TX signaling_speed_gbd | 26.5625 ± 100 ppm |
| TX total_avg_launch_power_dbm_max | 13.2 |
| TX avg_launch_power_per_lane_dbm | min -2.8, max 5.3 |
| TX oma_per_lane_dbm | min 0.2, max 5.7 |
| TX extinction_ratio_db_min | 3.5 |
| TX smsr_db_min | 30 |
| TX oma_minus_tdecq_per_lane_dbm_min_er_gt_4_5 | -1.2 |
| TX oma_minus_tdecq_per_lane_dbm_min_er_lt_4_5 | -1.1 |
| TX tdecq_db_max | 3.1 |
| TX avg_launch_power_off_transmitter_per_lane_dbm_max | -30 |
| TX rin_15_6_oma_db_hz_max | -132 |
| TX optical_return_loss_tolerance_db_max | 15.6 |
| TX reflectance_db_max | -26 |
| TX note | The unit column of this table is shifted against its rows — launch powers carry 'dBm dB', SMSR carries 'dB ps', the OMA-minus-TDECQ rows carry 'dBm dB/Hz'. The values and their row labels do correspond, so the table is readable and is transcribed here with the units corrected to the ones the quantities require. The receiver table on the following page is not readable; see rx.table_integrity_note. |
| RX signaling_speed_gbd | 26.5625 ± 100 ppm |
| RX table_integrity_note | THIS TABLE CANNOT BE READ AND NOTHING FROM IT IS RECORDED AS A PARAMETER. Its row labels and its values do not correspond, and at least six rows carry a unit or a sign that is impossible for the quantity named. As printed: a second row headed 'Signaling speed per lane' carries -9.1 to 5.3 dBm; a row headed 'Center wavelength' carries 5.7 dBm; 'Damage threshold each lane' carries 4.5 with unit dB; 'Average receive power each lane' carries a lone 6.3 in the Minimum column; 'Receive Power (OMAouter) each lane' carries the literal text RS; 'Receiver reflectance' carries -25.1 dBm in the Minimum column; 'Stressed Receiver sensitivity (OMAouter)' carries 0.5 dB in the Minimum column; and 'Stressed eye closure for PAM4 (SECQ)' carries -26 dB, where a stressed eye closure is a positive penalty of a few dB. A reading in which the labels are offset from the values by two rows makes several of them land plausibly — 5.7 dBm as the receive OMA maximum matches the transmitter's OMA maximum exactly, RS matches the sensitivity, -26 dB matches a reflectance — but it is a reconstruction and reconstructing a receiver specification from a misprinted table is exactly what this dataset exists not to do. Two sensitivity figures are also given and they disagree: a row reading -11.1 dBm, and note 1 giving RS = max(-6.6, SECQ-8) dBm at BER 2E-4, which for the SECQ values in play is around -4.6 dBm. Ask the manufacturer for a corrected page. |
| RX printed_rows | note Transcribed exactly as printed, labels and values as they appear, so a reader can check the claim above without the document in hand. Not to be used as parameters., row_signaling_speed_per_lane_second_occurrence -9.1 to 5.3 dBm, row_center_wavelength 5.7 dBm maximum, row_damage_threshold_each_lane 4.5 dB maximum, row_average_receive_power_each_lane 6.3, Minimum column, row_receive_power_omaouter_each_lane RS, note 1, row_receiver_reflectance -25.1 dBm, Minimum column, row_receiver_sensitivity_omaouter_each_lane -11.1 dBm maximum, row_stressed_receiver_sensitivity_omaouter 0.5 dB, Minimum column, row_stressed_eye_closure_secq -26 dB maximum, note_1 RS = max(-6.6, SECQ-8) dBm, BER@2E-4 |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| ieee_channel_insertion_loss_db |  | IEEE 802.3bs states the channel insertion loss allowance for 400GBASE-LR8. No copy is held here, so the figure is left null rather than filled from memory. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-18 and held since then pending this record. Not the GBC Photonics coding register snapshot of 2026-07-03: no register row ids, no lab or field confirmation, so every row is status=untested. Two entries, one carrying a part number. No GBC Photonics native row. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| Juniper | 740-082823 (QDD-400G-LR) | ➖ nicht getestet | Juniper's name carries no 8 and no reach suffix, where its 400G LR4-10 part is 740-096176 (QDD-400G-LR4-10). Two different eight-lane and four-lane interfaces whose OEM names differ by four characters. Confirm which is meant before substituting. |
| UfiSpace | - | ➖ nicht getestet | Listed as a generic 400G QSFP-DD port with no separate UfiSpace part number. |

## OEM-Teilenummern: 400GBASE-LR8 QSFP-DD

OEM part numbers listed against the eight-lane QDDSSLOLOE010CGP: eight LAN-WDM lanes multiplexed onto one duplex LC pair, 10 km. Not interchangeable with the four-lane 400G parts in this dataset — QDDSSLOCQE010CGP reaches the same 10 km on four CWDM lanes and is a different PMD. UfiSpace appears in the register with no part number of its own.

| Hersteller des Hosts | OEM-Teilenummer | Beziehung | Kodierung | Datenblatt | Anmerkungen |
|---|---|---|---|---|---|
| Juniper | 740-082823 (QDD-400G-LR) | gleichwertig | ➖ nicht getestet | - | Juniper's name carries no 8 and no reach suffix; confirm the interface before substituting.; Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 400gbase-x-qsfpdd ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Juniper](../hosts/juniper-qsfpdd.md) | ➖ nicht getestet | 32 | 764 | - |
| [UfiSpace](../hosts/ufispace-qsfpdd.md) | ➖ nicht getestet | 1 | 2 | - |

## Testprotokolle

-
