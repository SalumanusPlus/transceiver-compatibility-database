# Q28SSLOCQD002CGE - GBC Photonics QSFP28 100G-CWDM4

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 CWDM4 2km LC SINGLE RATE 100GbE Single Mode DML+PIN Ethernet Line

- Quelle: [`data/modules/Q28SSLOCQD002CGE.json`](../../../data/modules/Q28SSLOCQD002CGE.json)
- Datenblatt: [v.210721.01S](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-cwdm4-2km-lc-single-rate-100g-13885-100000-23105.pdf) (retrieved 2026-09-18)
- Product page: https://gbcphotonics.com/en/qsfp28-100g/1725-qsfp28-cwdm4.html

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / CWDM4 MSA; QSFP28 MSA |
| Standard | 100G-CWDM4 |
| Lanes x rate | 4 x 25.78125 Gb/s (NRZ) |
| Transmitter / receiver | DML (DFB) / PIN |
| Product page conflict | interface name — page says CWDM4, datasheet says the front page says "QSFP28 CWDM4 Transceiver" and the ordering table says "QSFP28 LR4 CWDM (1270/1290/1310/1330nm) 2km"; the product page is followed |
| Fiber / reach | SMF / SMF 2000 m |
| Connector | LC duplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.14, typ 3.3, max 3.47 V |
| Power draw max | 3.5 W |
| Wavelength lane0 | min 1264.5, typ 1271.0, max 1277.5 nm |
| Wavelength lane1 | min 1284.5, typ 1291.0, max 1297.5 nm |
| Wavelength lane2 | min 1304.5, typ 1311.0, max 1317.5 nm |
| Wavelength lane3 | min 1324.5, typ 1331.0, max 1337.5 nm |
| TX four_lane_wavelength_range_printed_rows | [{'label': 'λ1', 'minimum': 900, 'typical': None, 'maximum': None, 'unit': 'nm'}, {'label': 'λ2', 'minimum': None, 'typical': None, 'maximum': 10, 'unit': 'nm'}, {'label': 'λ3', 'minimum': None, 'typical': 0.46, 'maximum': None, 'unit': 'nm'}, {'label': 'λ4', 'minimum': None, 'typical': 95, 'maximum': None, 'unit': 'nm'}] |
| TX four_lane_wavelength_range_note | Transcribed verbatim and unusable. See datasheet.defects. No transmit wavelength is derived from this table. |
| TX total_launch_power_dbm_max | 8.5 |
| TX avg_launch_power_per_lane_dbm | min -6.5, max 2.5 |
| TX avg_launch_power_note | Note 1: the minimum value is informative. |
| TX oma_per_lane_dbm | min -4, max 2.5 |
| TX extinction_ratio_db_min | 3.5 |
| TX smsr_db_min | 30 |
| TX tpd_per_lane_db_max | 3 |
| TX avg_launch_power_off_transmitter_per_lane_dbm_max | -30 |
| TX rin_db_hz_max | -130 |
| TX optical_return_loss_tolerance_db_max | 20 |
| TX reflectance_db_max | -12 |
| TX eye_mask | X1 0.31, X2 0.4, X3 0.45, Y1 0.34, Y2 0.38, Y3 0.4 |
| TX eye_mask_note | Note 2: hit ratio 5 x 10^-5. Printed with the unit "mv", which is wrong — see defects. The six coordinates are identical to the gen.2 sibling's. |
| TX oma_minus_tdp_per_lane_dbm_min |  |
| TX oma_minus_tdp_note | Not published on this sheet. The gen.2 sibling gives -5.0 dBm. |
| RX four_lane_wavelength_range_nm | λ1 {'min': 1264.5, 'typ': 1271, 'max': 1277.5}, λ2 {'min': 1284.5, 'typ': 1291, 'max': 1297.5}, λ3 {'min': 1304.5, 'typ': 1311, 'max': 1317.5}, λ4 {'min': 1324.5, 'typ': 1331, 'max': 1337.5} |
| RX overload_per_lane_dbm_min | 3.5 |
| RX avg_receive_power_per_lane_dbm | min -11.5, max 2.5 |
| RX sensitivity_oma_per_lane_dbm_max | -10 |
| RX sensitivity_note | Note 3: measured with a PRBS 2^31-1 pattern at 25.78125 Gb/s against a BER of 5E-5 or better. Unstressed. |
| RX stressed_sensitivity_oma_per_lane_dbm_max |  |
| RX stressed_sensitivity_note | Not published on this sheet. The gen.2 sibling gives -7.3 dBm, and publishes a stressed receive eye mask, VECP and J2/J4 jitter tolerances with it. None of that appears here. |
| RX return_loss_db_min | -26 |
| RX return_loss_note | Printed as a minimum. See defects. |
| RX los_deassert_dbm_max | -12 |
| RX los_assert_dbm_min | -20 |
| RX los_hysteresis_printed | min 0.5, max 6 |
| RX los_hysteresis_note | Printed with the unit dBm; hysteresis belongs in dB. See defects. |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_db | 6.0 | tx.oma_per_lane_dbm.min - rx.sensitivity_oma_per_lane_dbm_max = -4 - (-10). Identical to the gen.2 sibling's 6.0 dB, from identical figures. |
| stressed_oma_link_budget_db |  | This datasheet publishes no stressed receiver sensitivity. The gen.2 sibling's 3.3 dB stressed budget has no counterpart here and must not be read across — the two are different product lines and nothing shows they share a receiver. |
| msa_channel_insertion_loss_db |  | The CWDM4 MSA channel insertion loss allocation is not stated in this datasheet and no copy of the MSA document is held here. Left null rather than filled from memory. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-18. It has exactly one line: Infinera, with a real Infinera part number. No native GBC Photonics row, and no other host. Not the GBC Photonics coding register snapshot of 2026-07-03, which does not cover this part: no register row ids, no lab or field confirmation, so the row is status=untested. This is a fifth distinct shape for a published list in this dataset, and the only one where a host row carries a real OEM part number while the native row is absent altogether. The others are: a full vendor register with graded rows; a published list with a native row and five or six hosts; a published list with the native row alone, its part number written N/A (Q28SSMOBQD002CGP); a published list with hosts and no native row, every entry N/A (O-band channels 83 and 93); and a published section with nothing in it at all (QDDSSMOBQE002CGP). What a buyer can take from this one is narrow: one host coding is advertised, nothing is said about any other, and nothing is said about the factory default. Do not read the gen.2 sibling's register across — Q28SSLOCQD002CGP has nineteen graded rows from the vendor register, including four marked conditional and two incompatible, and it is a different product line. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| Infinera | TOM-100G-Q-CWDM4 | ➖ nicht getestet | A real Infinera part number, not a generic port description, and the only row on the page. The same Infinera part number appears against the gen.2 sibling Q28SSLOCQD002CGP, where it is graded compatible from the GBC Photonics coding register. Here it is untested: the part number is the same, the evidence is not. A register row records coding released and in use; a published-list row records only that the vendor advertises it. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100gbase-x-qsfp28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Infinera](../hosts/infinera.md) | ➖ nicht getestet | 1 | 12 | - |

## Testprotokolle

-
