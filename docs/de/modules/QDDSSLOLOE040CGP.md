# QDDSSLOLOE040CGP - GBC Photonics QSFP-DD 400GBASE-ER8

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP-DD ER8 1310nm 40km LC SINGLE RATE 400GbE Single Mode EML

- Quelle: [`data/modules/QDDSSLOLOE040CGP.json`](../../../data/modules/QDDSSLOLOE040CGP.json)
- Datenblatt: [v.210401.01H](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp-dd-er8-1310nm-40km-lc-single-ra-2516-100000-23001.pdf) (retrieved 2026-09-18)
- [Produktseite · GBC Photonics](https://gbcphotonics.com/en/qsfp-dd-400g/1658-qsfp-dd-er8.html)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP-DD / QSFP-DD MSA |
| Standard | 400GBASE-ER8 |
| Lanes x rate | 8 x 53.125 Gb/s (PAM4) |
| Transmitter / receiver | EML / not stated |
| Product page conflict | transmit wavelength and transmission method — page says Długość fali TX: 1310 nm; Sposób transmisji: 1310 nm, datasheet says eight LAN-WDM lanes from 1273.54 to 1309.14 nm; the datasheet is followed |
| Product page conflict | module type and transmission type — page says Typ modułu: Duplex; Typ transmisji: Duplex, datasheet says LC duplex connector, eight LAN-WDM lanes multiplexed; the partly correct is followed |
| Fiber / reach | SMF G.652 / SMF 40000 m |
| Connector | LC duplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 15.4 W |
| Wavelength lane1 | min 1272.55, typ 1273.54, max 1274.54 nm |
| Wavelength lane2 | min 1276.89, typ 1277.89, max 1278.89 nm |
| Wavelength lane3 | min 1281.25, typ 1282.26, max 1283.27 nm |
| Wavelength lane4 | min 1285.65, typ 1286.66, max 1287.68 nm |
| Wavelength lane5 | min 1294.53, typ 1295.56, max 1296.59 nm |
| Wavelength lane6 | min 1299.02, typ 1300.05, max 1301.09 nm |
| Wavelength lane7 | min 1303.54, typ 1304.58, max 1305.63 nm |
| Wavelength lane8 | min 1308.09, typ 1309.14, max 1310.19 nm |
| TX signaling_speed_gbd | 26.5625 ± 100 ppm |
| TX total_avg_launch_power_dbm_max | 14.6 |
| TX avg_launch_power_per_lane_dbm | min -0.6, max 5.6 |
| TX oma_per_lane_dbm | min 2.4, max 6.4 |
| TX extinction_ratio_db_min | 6 |
| TX smsr_db_min | 30 |
| TX tdecq_db_max | 3.4 |
| TX avg_launch_power_off_transmitter_per_lane_dbm_max | -30 |
| TX rin15_oma_db_hz_max | -132 |
| TX optical_return_loss_tolerance_db_max | 15 |
| TX reflectance_db_max | -26 |
| RX signaling_speed_gbd | 26.5625 ± 100 ppm |
| RX avg_receive_power_per_lane_dbm | min -18.6, max -4.4 |
| RX receive_power_oma_per_lane_dbm_max | -3.6 |
| RX inter_lane_receive_power_difference_oma_db_max | 5.8 |
| RX inter_lane_note | A limit no other module in this dataset states: the OMA received on any two lanes may not differ by more than 5.8 dB. On an eight-lane multiplexed link that is a constraint on the demultiplexer and on wavelength-dependent fibre loss, not on the module. |
| RX damage_threshold_per_lane_dbm_min | -3.4 |
| RX sensitivity_oma_per_lane_dbm_max | RS = max(-16.1, SECQ - 17.5) |
| RX sensitivity_note | Datasheet note 1, given as a formula and defined in words: RS = max(-16.1, SECQ - 17.5) in dBm, and the BER for the requirement is 2 x 10^-4 before FEC. A conditional limit like the SR8's: -16.1 dBm against a clean transmitter, relaxing as stressed eye closure grows past 1.4 dB. With the 3.4 dB TDECQ ceiling this table allows, the required sensitivity becomes -14.1 dBm. |
| RX los_assert_dbm_min | -30 |
| RX los_deassert_dbm_max | -20.6 |
| RX los_hysteresis_db_min | 0.5 |
| RX reflectance_db_max | -26 |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_clean_transmitter_db | 18.5 | tx.oma_per_lane_dbm.min - (-16.1) = 2.4 - (-16.1). Valid where the transmitter's stressed eye closure is 1.4 dB or less, the branch of the max() in which the sensitivity limit is -16.1 dBm. |
| oma_link_budget_worst_case_transmitter_db | 16.5 | tx.oma_per_lane_dbm.min - (3.4 - 17.5) = 2.4 - (-14.1). At the 3.4 dB TDECQ ceiling this table allows. Unlike the SR8, both branches here are comfortably positive, so both are published. |
| ieee_channel_insertion_loss_db |  | The amendment that specifies 400GBASE-ER8 states the channel insertion loss allowance. No copy is held here, and the datasheet's own amendment citation is doubtful, so nothing is filled in. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-18. Four entries, none carrying a part number, and **no native GBC Photonics row**. Not the GBC Photonics coding register snapshot of 2026-07-03, which does not cover this part: no register row ids, no lab or field confirmation, so every row is status=untested. This is the same shape as O-band channels 83 and 93 — host vendors named, own manufacturer absent. The vendor set is distinctive: Nokia and UfiSpace appear here and on no other published list in this dataset, while Cisco, Arista and Huawei, which appear on most, do not. Nothing should be read across from the 10 km sibling QDDSSLOLOE010CGP, which is a different part with its own register. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| Edgecore | - | ➖ nicht getestet | Listed as a generic 400G QSFP-DD port with no separate Edgecore part number. |
| Juniper | - | ➖ nicht getestet | Listed as a generic 400G QSFP-DD port with no separate Juniper part number. |
| Nokia | - | ➖ nicht getestet | Listed as a generic 400G QSFP-DD port with no separate Nokia part number. Nokia appears on no other published compatibility list in this dataset, only in the vendor register. |
| UfiSpace | - | ➖ nicht getestet | Listed as a generic 400G QSFP-DD port with no separate UfiSpace part number. UfiSpace appears on no other published compatibility list in this dataset, only in the vendor register — which fits a 40 km 400G part aimed at disaggregated transport hardware. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 400gbase-x-qsfpdd ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Juniper](../hosts/juniper-qsfpdd.md) | ➖ nicht getestet | 32 | 764 | - |
| [Nokia](../hosts/nokia-qsfpdd.md) | ➖ nicht getestet | 11 | 416 | - |
| [UfiSpace](../hosts/ufispace-qsfpdd.md) | ➖ nicht getestet | 1 | 2 | - |

## Testprotokolle

-
