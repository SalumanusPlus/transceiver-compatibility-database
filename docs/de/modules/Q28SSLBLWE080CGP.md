# Q28SSLBLWE080CGP - GBC Photonics QSFP28 100G-ZR4 BiDi (LWDM4)

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

100GBASE-ZR4 BiDi QSFP28 Transceiver LWDM4 80km Single LC SMF Side B

- Quelle: [`data/modules/Q28SSLBLWE080CGP.json`](../../../data/modules/Q28SSLBLWE080CGP.json)
- Datenblatt: [v.210702.01D](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-q28sslblwe080cgp-100gbase-zr4-bidi-qsfp28-transceiv-14316-100000-33464.pdf) (retrieved 2026-09-18)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / QSFP28 MSA; SFF-8636; SFF-8679 |
| Standard | 100G-ZR4 BiDi (LWDM4) |
| Lanes x rate | 4 x 25.78125 Gb/s (NRZ) |
| Transmitter / receiver | EML / PIN |
| Optical amplifier | SOA |
| Product page conflict | transmission medium — page says Medium transmisyjne: Singlemode / Multimode, datasheet says SMF, up to 80 km; the datasheet is followed |
| Product page conflict | transmit wavelength — page says Długość fali TX: Lan-WDM nm, datasheet says four lanes at 1295.56, 1300.05, 1304.58, 1309.14 nm; the datasheet is followed |
| Product page conflict | operating temperature — page says row absent, datasheet says 0 to +70 °C; the datasheet is followed |
| BiDi | side B · TX [1295.56, 1300.05, 1304.58, 1309.14] nm · RX [1273.55, 1277.89, 1282.26, 1286.66] nm · pairs with Q28SSLALWE080CGP |
| Fiber / reach | SMF / SMF 80000 m |
| Connector | LC simplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 5.5 W |
| Wavelength tx | [{'min': 1294.53, 'typ': 1295.56, 'max': 1296.59}, {'min': 1299.02, 'typ': 1300.05, 'max': 1301.09}, {'min': 1303.54, 'typ': 1304.58, 'max': 1305.63}, {'min': 1308.09, 'typ': 1309.14, 'max': 1310.09}] nm |
| Wavelength rx | [{'min': 1272.55, 'typ': 1273.55, 'max': 1274.54}, {'min': 1276.89, 'typ': 1277.89, 'max': 1278.89}, {'min': 1281.25, 'typ': 1282.26, 'max': 1283.27}, {'min': 1285.65, 'typ': 1286.66, 'max': 1287.68}] nm |
| TX lane_center_wavelengths_nm | [{'min': 1294.53, 'typ': 1295.56, 'max': 1296.59}, {'min': 1299.02, 'typ': 1300.05, 'max': 1301.09}, {'min': 1303.54, 'typ': 1304.58, 'max': 1305.63}, {'min': 1308.09, 'typ': 1309.14, 'max': 1310.09}] |
| TX signaling_rate_gbps_per_lane | 25.78125 |
| TX smsr_db_min | 30 |
| TX total_launch_power_dbm_min | 8.0 |
| TX avg_launch_power_per_lane_dbm | min 2.0, max 6.0 |
| TX extinction_ratio_db_min | 6.0 |
| TX launch_power_difference_between_lanes_oma_db_max | 3.6 |
| TX avg_launch_power_off_transmitter_per_lane_dbm_max | -30 |
| TX reflectance_db_max | -12 |
| TX rin20_oma_db_hz_max | -130 |
| TX optical_return_loss_tolerance_db_max | 20 |
| TX eye_mask | X1 0.25, X2 0.4, X3 0.45, Y1 0.25, Y2 0.28, Y3 0.4 |
| RX lane_center_wavelengths_nm | [{'min': 1272.55, 'typ': 1273.55, 'max': 1274.54}, {'min': 1276.89, 'typ': 1277.89, 'max': 1278.89}, {'min': 1281.25, 'typ': 1282.26, 'max': 1283.27}, {'min': 1285.65, 'typ': 1286.66, 'max': 1287.68}] |
| RX signaling_rate_gbps_per_lane | 25.78125 |
| RX avg_receive_power_per_lane_dbm | min -30, max -7 |
| RX input_saturation_power_per_lane_dbm_max | -7 |
| RX reflectance_db_max | -26 |
| RX sensitivity_avg_per_lane_dbm_max | -26 |
| RX sensitivity_note | Note 1: measured at 25.78125 Gb/s with **ER = 8.2 dB**, a BER of 5E-5 or better and a PRBS 2^31-1 NRZ pattern. **The test transmitter is better than this module's own specification allows.** The transmitter table sets an extinction ratio minimum of 6.0 dB; the sensitivity is measured against 8.2 dB. A compliant transmitter at 6.0 dB ER will not deliver the same sensitivity, so the -26 dBm figure is an upper bound on what is available and not a worst-case pairing. The budget below inherits that caveat. |
| RX los_assert_dbm_min | -40 |
| RX los_deassert_dbm_max | -27 |
| RX los_hysteresis_db_min | 0.5 |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| avg_power_link_budget_db | 28.0 | tx.avg_launch_power_per_lane_dbm.min - rx.sensitivity_avg_per_lane_dbm_max = 2.0 - (-26). Second largest budget in this dataset, after the three duplex ZR4 modules at 30.0 dB. **Read it with the sensitivity caveat**: the -26 dBm is measured with an 8.2 dB extinction ratio where this module's own transmitter minimum is 6.0 dB. |
| ieee_channel_insertion_loss_db |  | No IEEE PMD covers this interface, so there is no clause to cite for a channel allowance. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-18. Three entries, of which only the native GBC row carries a part number and it carries this module's own — the **B-side** code, correctly. Not the GBC Photonics coding register snapshot of 2026-07-03, which does not cover this part: no register row ids, no lab or field confirmation, so both host rows are status=untested. **The two halves of this pair are coded alike.** The A-side list names the same three vendors in the same way, with its own part number in the native row. That is worth recording because it is not a rule: the 40 km BiDi pair in this dataset carries different Juniper part numbers on its two halves — 740-173676 on the A side and 740-173677 on the B — so a buyer still has to check both pages rather than assume. Here checking both confirms they match. The release 0.60.0 note on this register, written before this page was supplied, said the A-side list must not be read across; that was the right caution and the reading it warned against turns out to have been correct anyway. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| GBC Photonics | Q28SSLBLWE080CGP | ✅ kompatibel | Native coding, factory default. The row carries the B-side part number and gets both the side letter and position 10 right. Worth checking on a BiDi page: the 40 km BiDi pair in this dataset has a page whose GBC row prints a different letter at position 10 from its own product code, and this pair's pages do not. |
| Cisco | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Cisco part number, exactly as on the A-side page. |
| Huawei | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Huawei part number, exactly as on the A-side page. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100gbase-x-qsfp28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Cisco](../hosts/cisco.md) | ➖ nicht getestet | 54 | 814 | - |
| [Huawei](../hosts/huawei.md) | ➖ nicht getestet | 20 | 192 | - |

## Testprotokolle

-
