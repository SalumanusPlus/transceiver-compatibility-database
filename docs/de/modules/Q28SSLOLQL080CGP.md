# Q28SSLOLQL080CGP - GBC Photonics QSFP28 100G-ZR4

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 ZR4 LOW POWER 4.5W 1310nm 80km LC SINGLE RATE 100GbE Single Mode EML+PIN SOA

- Quelle: [`data/modules/Q28SSLOLQL080CGP.json`](../../../data/modules/Q28SSLOLQL080CGP.json)
- Datenblatt: [v.240128.01H](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-zr4-low-power-45w-1310nm-80km-14289-100000-33437.pdf) (retrieved 2026-09-18)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / QSFP28 MSA |
| Standard | 100G-ZR4 |
| Lanes x rate | 4 x 25.78125 Gb/s (NRZ) |
| Transmitter / receiver | EML / PIN |
| Optical amplifier | SOA |
| Product page conflict | part number — page says Q28SSLOLQE080CGP in the key features line, datasheet says Q28SSLOLQL080CGP; the datasheet is followed |
| Product page conflict | transmit wavelength — page says "Lan-WDM nm", with no figure, datasheet says four LAN-WDM lanes at 1295.56, 1300.05, 1304.58 and 1309.14 nm; the datasheet is followed |
| Fiber / reach | SMF G.652 / SMF 80000 m |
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
| TX smsr_db_min | 30 |
| TX total_avg_launch_power_dbm | min 8.0, max 12.5 |
| TX avg_launch_power_per_lane_dbm | min 2.0, max 6.5 |
| TX launch_power_arithmetic_note | The totals are consistent with four lanes: 2.0 dBm per lane gives 8.02 dBm and 6.5 dBm gives 12.52 dBm, against the stated 8.0 and 12.5. |
| TX launch_power_difference_between_lanes_db_max | 3 |
| TX launch_power_difference_unit_note | Printed in dBm. A difference between two powers is a ratio and its unit is dB. Transcribed as dB with the error noted. |
| TX avg_launch_power_off_transmitter_per_lane_dbm_max | -30 |
| TX extinction_ratio_db_min | 6 |
| TX extinction_ratio_note | 6 dB, against 4 dB on the other LAN-WDM modules in this dataset. |
| TX optical_return_loss_tolerance_db_max | 20 |
| TX reflectance_db_max | -12 |
| TX eye_mask | X1 0.25, X2 0.4, X3 0.45, Y1 0.25, Y2 0.28, Y3 0.4 |
| TX eye_mask_margin_pct | 5 |
| TX eye_mask_note | Same mask as the other LAN-WDM modules here. The 5 % mask margin row is unique to this datasheet. |
| TX note | The transmitter Data Rate row carries an 'At 1 MHz' remark, which belongs to a voltage measurement and not to a data rate. Transcribed as printed. |
| RX signaling_speed_gbps_per_lane | 25.78125 ± 100 ppm |
| RX avg_receive_power_per_lane_dbm | min -28, max -7 |
| RX receive_power_oma_per_lane_dbm_max | -7 |
| RX sensitivity_avg_per_lane_dbm_max | -28 |
| RX sensitivity_note | Datasheet note 1: specified at BER 5E-5 with FEC, a pre-FEC figure. |
| RX electrical_upper_cutoff_frequency_ghz_3db | 31 |
| RX electrical_cutoff_note | The only datasheet in this dataset to state a receiver electrical bandwidth. |
| RX damage_threshold_per_lane_dbm_min | 6.5 |
| RX reflectance_db_max | -26 |
| RX los_assert_dbm_min | -40 |
| RX los_deassert_dbm_max | -29 |
| RX los_hysteresis_db_min | 0.5 |
| RX los_note | LOS thresholds are 14 dB deeper than on the 10 km LAN-WDM part, which asserts at -26 dBm and de-asserts at -13 dBm. They have to be: this receiver operates down to -28 dBm. |
| RX note | The receiver block heads its wavelength rows 'Transmit wavelengths'. They are the receive wavelengths; the heading is carried over from the transmitter block above. |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| avg_power_link_budget_db | 30.0 | tx.avg_launch_power_per_lane_dbm.min - rx.sensitivity_avg_per_lane_dbm_max = 2.0 - (-28). Largest budget in this dataset by a wide margin: the 40 km BiDi part with an APD manages 18.5 dB in OMA and the 20 km eLR4 11.6 dB. |
| receiver_dynamic_range_db | 21.0 | rx.avg_receive_power_per_lane_dbm.max - rx.avg_receive_power_per_lane_dbm.min = -7 - (-28) |
| back_to_back_attenuation_db | 9.0 | tx.avg_launch_power_per_lane_dbm.min - rx.avg_receive_power_per_lane_dbm.max = 2.0 - (-7). A warning, not a budget. Two of these modules joined directly need 9.0 dB of attenuation at minimum launch and 13.5 dB at maximum before the receiver will work. Worse, the maximum launch power of 6.5 dBm per lane is exactly the receiver damage threshold of 6.5 dBm: a short link at the top of the launch window sits on the damage limit with no margin at all. Attenuate before connecting. |
| ieee_channel_insertion_loss_db |  | No standard covers an 80 km LAN-WDM link at 100G, so there is no clause to cite and nothing is filled in. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-18. Not the GBC Photonics coding register snapshot of 2026-07-03: no register row id, no lab or field confirmation, so the host row is status=untested. Two entries, of which only the native GBC row carries a part number. Note that the same page writes this module's part number two different ways; see product_page_conflict on the module record before ordering against anything copied from it. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| GBC Photonics | Q28SSLOLQL080CGP | ✅ kompatibel | Native coding, factory default. This row carries the correct part number, with L in the laser field — unlike the key features line on the same page, which writes E. |
| Cisco | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Cisco part number. The only host on the list. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100gbase-x-qsfp28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Cisco](../hosts/cisco.md) | ➖ nicht getestet | 54 | 814 | - |

## Testprotokolle

-
