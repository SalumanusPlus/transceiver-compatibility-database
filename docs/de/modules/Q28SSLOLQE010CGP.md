# Q28SSLOLQE010CGP - GBC Photonics QSFP28 100GBASE-LR4

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 LR4 1310nm 10km LC, single rate 100GbE, single-mode, EML transmitter + PIN receiver

- Quelle: [`data/modules/Q28SSLOLQE010CGP.json`](../../../data/modules/Q28SSLOLQE010CGP.json)
- Datenblatt: [v.221114.01H](https://gbcphotonics.com/index.php?controller=attachment&id_attachment=499) (retrieved 2026-09-17)
- Product page: https://gbcphotonics.com/en/qsfp28-100g/2143-qsfp28-lr4.html

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / QSFP28 MSA (SFF-8665 / SFF-8636) |
| Standard | 100GBASE-LR4 (IEEE 802.3-2012 Clause 88 (100GBASE-LR4)) |
| Lanes x rate | 4 x 25.78125 Gb/s (NRZ) |
| Transmitter / receiver | EML / PIN |
| Fiber / reach | SMF G.652 / SMF 10000 m |
| Connector | LC duplex (UPC) |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 4.0 W |
| Wavelength lane0 | min 1294.53, typ 1295.56, max 1296.59 nm |
| Wavelength lane1 | min 1299.02, typ 1300.05, max 1301.09 nm |
| Wavelength lane2 | min 1303.54, typ 1304.58, max 1305.63 nm |
| Wavelength lane3 | min 1308.09, typ 1309.14, max 1310.19 nm |
| TX total_avg_output_power_dbm_max | 10.5 |
| TX avg_launch_power_per_lane_dbm | min -4.3, max 4.5 |
| TX oma_per_lane_dbm | min -1.3, max 4.5 |
| TX oma_minus_tdp_per_lane_dbm_min | -2.3 |
| TX tdp_db_max | 2.2 |
| TX extinction_ratio_db_min | 4.0 |
| TX smsr_db_min | 30 |
| TX reflectance_db_max | -12 |
| TX eye_mask | X1 0.25, X2 0.4, X3 0.45, Y1 0.25, Y2 0.28, Y3 0.4 |
| RX avg_receive_power_per_lane_dbm | min -10.6, max 4.5 |
| RX sensitivity_oma_per_lane_dbm_max | -8.6 |
| RX stressed_sensitivity_oma_per_lane_dbm_max | -6.8 |
| RX receive_power_oma_per_lane_dbm_max | 4.5 |
| RX channel_power_difference_db_max | 5.5 |
| RX damage_threshold_per_lane_dbm_min | 5.5 |
| RX optical_return_loss_db_min | 26 |
| RX los_assert_dbm_min | -26 |
| RX los_deassert_dbm_max | -13 |
| RX los_hysteresis_db_min | 0.5 |
| RX vecp_db_typ | 1.8 |
| RX j2_jitter_ui_typ | 0.3 |
| RX j9_jitter_ui_typ | 0.47 |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_db | 7.3 | oma_per_lane_dbm.min - sensitivity_oma_per_lane_dbm_max = -1.3 - (-8.6) |
| ieee_channel_insertion_loss_db | 6.3 | IEEE 802.3 Clause 88, 10 km SMF at 1295-1310 nm |
| ieee_power_budget_db | 8.5 | IEEE 802.3 Table 88-8 (includes 2.2 dB TDP allocation) |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: GBC Photonics coding/compatibility register maintained by the vendor engineering team. Status meanings: compatible = coding released and in use; conditional = works with a documented restriction; untested = coding exists, no lab or field confirmation; incompatible = confirmed not to work. Snapshot 2026-07-03.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| Alcatel-Lucent | QSFP-100G-LR4 (903878-90) | ✅ kompatibel |  |
| Arista | QSFP-100G-LR4 | ✅ kompatibel | Confirmed by field test 2024-07-19, see T-2024-07-19-0001. |
| Aruba (HPE) | JL310A | ⚠️ bedingt kompatibel | Host validates a serial-number based checksum. Modules are programmed to order for this host (lead time approx. 72 h). One hardware revision cannot be coded for JL310A because the checksum cannot be computed; that revision is flagged incompatible in the register (row 60558). |
| Ciena | XCVR-Q10V31 | ✅ kompatibel | Confirmed by field test on Ciena 5120, see T-2024-11-00-0002. |
| Ciena | XCVR-Q10V01 | ❌ inkompatibel | Fails on Ciena 5120 with this coding, see T-2024-11-00-0003. Use XCVR-Q10V31 coding instead. |
| Cisco | QSFP-100G-LR4-S | ✅ kompatibel |  |
| Dell | 407-BCDH | ✅ kompatibel |  |
| Dell | 407-BCDH-I | ✅ kompatibel |  |
| Dell | QSFP28-100G-LR4 | ➖ nicht getestet |  |
| Edgecore | ET7402-LR4 | ✅ kompatibel |  |
| Edgecore | ET7402-LR4-I | ✅ kompatibel |  |
| Emerge | - | ✅ kompatibel | Vendor-level coding, no OEM part number assigned. |
| Extreme | 10403 | ✅ kompatibel |  |
| Fortinet | FN-TRAN-QSFP28-LR | ✅ kompatibel |  |
| GBC Photonics | Q28SSLOLQE010CGP | ✅ kompatibel | Native (factory) coding. |
| H3C | JL275A | ❌ inkompatibel | Host requires a checksum that cannot be computed for this module; link does not come up with this coding. |
| Huawei | QSFP28-100G-LR4 | ✅ kompatibel |  |
| Huawei | 02311KNU | ✅ kompatibel |  |
| Huawei | 02311KNU-I | ✅ kompatibel |  |
| Huawei | 02312BSS | ✅ kompatibel |  |
| Infinera | TOM-100G-Q-LR4 | ✅ kompatibel | Confirmed by field test on MXP200GOTN, see T-2024-04-00-0004. |
| Intel | E100GQSFP28LRX | ➖ nicht getestet |  |
| Juniper | QSFP-100G-LR4-D (740-073859) | ✅ kompatibel |  |
| NVIDIA / Mellanox | MMA1L10-CR | ✅ kompatibel |  |
| MikroTik | Q28+31DLC10D | ➖ nicht getestet |  |
| Nokia | 3HE10550AA | ✅ kompatibel |  |
| Nokia | 3AL82074AA | ✅ kompatibel |  |
| Nokia | 3FE73400AA | ✅ kompatibel | Confirmed by field test in a 7360 ISAM FANT card, see T-2025-00-00-0005. |
| Palo Alto Networks | PAN-QSFP28-100GBASE-LR4 | ➖ nicht getestet | Register note: not confirmed to work. |
| UfiSpace | - | ✅ kompatibel | Vendor-level coding, no OEM part number assigned. |

## Testprotokolle

| Test | Plattform | Firmware | Kodierung | Ergebnis | DDM | Datum | Quelle |
|---|---|---|---|---|---|---|---|
| [T-2024-04-00-0004](../../../data/tests/2024/04/T-2024-04-00-0004.json) | Infinera MXP200GOTN | n/r | infinera | ✅ bestanden | n/r | 2024-04 | field-report |
| [T-2024-07-19-0001](../../../data/tests/2024/07/T-2024-07-19-0001.json) | Arista (model not recorded) | n/r | arista | ✅ bestanden | n/r | 2024-07-19 | field-report |
| [T-2024-11-00-0002](../../../data/tests/2024/11/T-2024-11-00-0002.json) | Ciena 5120 | n/r | ciena | ✅ bestanden | n/r | 2024-11 | field-report |
| [T-2024-11-00-0003](../../../data/tests/2024/11/T-2024-11-00-0003.json) | Ciena 5120 | n/r | ciena | ❌ fehlgeschlagen | n/r | 2024-11 | field-report |
| [T-2025-00-00-0005](../../../data/tests/2025/T-2025-00-00-0005.json) | Nokia FANT network termination card | n/r | nokia | ✅ bestanden | n/r | 2025 | field-report |
