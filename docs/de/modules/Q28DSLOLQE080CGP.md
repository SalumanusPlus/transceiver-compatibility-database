# Q28DSLOLQE080CGP - GBC Photonics QSFP28 100G-ZR4 / OTU4 4I1-9D1F

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 ZR4 1310nm 80km LC DUAL RATE 100GbE/OTU4 Single Mode EML+PIN SOA

- Quelle: [`data/modules/Q28DSLOLQE080CGP.json`](../../../data/modules/Q28DSLOLQE080CGP.json)
- Datenblatt: [v.230623.01H](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-zr4-1310nm-80km-lc-dual-rate-14274-100000-33410.pdf) (retrieved 2026-09-18)
- [Produktseite · GBC Photonics](https://gbcphotonics.com/en/qsfp28-100g/2153-qsfp28-zr4.html)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / QSFP28 MSA |
| Standard | 100G-ZR4 / OTU4 4I1-9D1F |
| Lanes x rate | 4 x 25.78125 Gb/s (NRZ) |
| Transmitter / receiver | EML / PIN |
| Optical amplifier | SOA |
| Product page conflict | transmit wavelength — page says Długość fali TX: 1310 nm, datasheet says four LAN-WDM lanes spanning 1294.53 to 1310.19 nm; the datasheet is followed |
| Product page conflict | module type and transmission type — page says Typ modułu: Duplex; Typ transmisji: Duplex, datasheet says LC duplex connector, four LAN-WDM lanes multiplexed; the partly correct is followed |
| Rates | 100G-ZR4 103.125 Gb/s with FEC · OTU4 4I1-9D1F 111.81 Gb/s with FEC |
| Fiber / reach | SMF G.652 / SMF 80000 m |
| Connector | LC duplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 5.5 W |
| Wavelength lane0 | min 1294.53, max 1296.59 nm |
| Wavelength lane1 | min 1299.02, max 1301.09 nm |
| Wavelength lane2 | min 1303.54, max 1305.63 nm |
| Wavelength lane3 | min 1308.09, max 1310.19 nm |
| TX signaling_speed_gbps_per_lane | 25.78125 ± 100 ppm (Ethernet) / 27.9525 ± 20 ppm (OTU4) |
| TX lane_wavelength_windows_nm | lane0 {'min': 1294.53, 'max': 1296.59}, lane1 {'min': 1299.02, 'max': 1301.09}, lane2 {'min': 1303.54, 'max': 1305.63}, lane3 {'min': 1308.09, 'max': 1310.19} |
| TX smsr_db_min | 30 |
| TX total_avg_launch_power_dbm | min 8.0, max 12.5 |
| TX avg_launch_power_per_lane_dbm | min 2.0, max 6.5 |
| TX launch_power_difference_between_lanes_db_max | 3 |
| TX avg_launch_power_off_transmitter_per_lane_dbm_max | -30 |
| TX extinction_ratio_db_min | 6 |
| TX extinction_ratio_note | One value for both framings. The dual-rate eLR4 in this dataset demands 4 dB in Ethernet and 7 dB in OTU4; this sheet makes no such distinction. |
| TX optical_return_loss_tolerance_db_max | 20 |
| TX reflectance_db_max | -12 |
| TX eye_mask | X1 0.25, X2 0.4, X3 0.45, Y1 0.25, Y2 0.28, Y3 0.4 |
| TX eye_mask_margin_pct | 5 |
| RX signaling_speed_gbps_per_lane | 25.78125 ± 100 ppm (Ethernet) / 27.9525 ± 20 ppm (OTU4) |
| RX lane_wavelength_windows_nm | identical to the transmit table, though labelled Transmit wavelengths |
| RX avg_receive_power_per_lane_dbm | min -28, max -7 |
| RX receive_power_oma_per_lane_dbm_max | -7 |
| RX reflectance_db_max | -26 |
| RX sensitivity_avg_per_lane_dbm_max | -28 |
| RX sensitivity_note | Footnote: specified at a BER of 5E-5 with FEC. Average power, and the only sensitivity this sheet states — there is no stressed figure. |
| RX electrical_upper_cutoff_frequency_ghz_3db | 31 |
| RX damage_threshold_per_lane_dbm_min | 6.5 |
| RX los_assert_dbm_min | -40 |
| RX los_deassert_dbm_max | -29 |
| RX los_hysteresis_db_min | 0.5 |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| avg_power_link_budget_db | 30.0 | tx.avg_launch_power_per_lane_dbm.min - rx.sensitivity_avg_per_lane_dbm_max = 2.0 - (-28). Identical to both single-rate ZR4 siblings', from identical figures, and valid in Ethernet and OTU4 framing alike because this sheet specifies one optical table for both. |
| ieee_channel_insertion_loss_db |  | No IEEE PMD covers this interface, so there is no clause to cite for a channel allowance. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-18. **One entry: Nokia, with a real Nokia part number, and no native GBC Photonics row.** Not the GBC Photonics coding register snapshot of 2026-07-03, which does not cover this part: no register row id, no lab or field confirmation, so the row is status=untested. The three ZR4 modules in this dataset have three disjoint published lists — this one names Nokia alone, the single-rate Q28SSLOLQE080CGP names seven vendors and no Nokia part number, and the low-power Q28SSLOLQL080CGP names two rows and no host part number at all. **Not one host part number is shared between them**, which for three modules with identical optics is worth knowing before assuming any coding carries across. None of them should be read across to another. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| Nokia | 1AB474800044 | ➖ nicht getestet | A real Nokia part number and the only entry on the page. It appears nowhere else in this dataset — the LR4 register carries three other Nokia numbers (3HE10550AA, 3AL82074AA, 3FE73400AA) and none of them is this. A dual-rate 80 km part carrying OTU4 and coded for one transport vendor is a coherent product story, and it is the narrowest published list of any module here that names a part number at all. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100gbase-x-qsfp28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Nokia](../hosts/nokia.md) | ➖ nicht getestet | 8 | 246 | - |

## Testprotokolle

-
