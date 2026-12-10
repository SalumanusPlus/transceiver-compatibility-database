# Q28SSLOLQE010CGP - GBC Photonics QSFP28 100GBASE-LR4

> Oryginalne uwagi po angielsku. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 LR4 1310nm 10km LC, single rate 100GbE, single-mode, EML transmitter + PIN receiver

- Źródło: [`data/modules/Q28SSLOLQE010CGP.json`](../../../data/modules/Q28SSLOLQE010CGP.json)
- Karta katalogowa: [v.221114.01H](https://gbcphotonics.com/index.php?controller=attachment&id_attachment=499) (retrieved 2026-09-17)
- [Strona produktu · GBC Photonics](https://gbcphotonics.com/en/qsfp28-100g/2143-qsfp28-lr4.html)
- Reviewed by: Maciej Pałka (engineer, SalumanusPlus), 2026-09-17, scope: datasheet transcription and coding register

## Karta katalogowa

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

## Wartości wyliczone (nie zmierzone)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_db | 7.3 | oma_per_lane_dbm.min - sensitivity_oma_per_lane_dbm_max = -1.3 - (-8.6) |
| ieee_channel_insertion_loss_db | 6.3 | IEEE 802.3 Clause 88, 10 km SMF at 1295-1310 nm |
| ieee_power_budget_db | 8.5 | IEEE 802.3 Table 88-8 (includes 2.2 dB TDP allocation) |

## Zmierzone partie

Brak opublikowanych pomiarów partii. Poniższe wartości to limity z karty katalogowej.

## Rejestr kompatybilności kodowań

Źródło: GBC Photonics coding/compatibility register maintained by the vendor engineering team. Status meanings: compatible = coding released and in use; conditional = works with a documented restriction; untested = coding exists, no lab or field confirmation; incompatible = confirmed not to work. Snapshot 2026-07-03.

| Producent hosta | Numer części OEM | Status | Uwagi |
|---|---|---|---|
| Alcatel-Lucent | QSFP-100G-LR4 (903878-90) | ✅ kompatybilny |  |
| Arista | QSFP-100G-LR4 | ✅ kompatybilny | Confirmed by field test 2024-07-19, see T-2024-07-19-0001. |
| Aruba (HPE) | JL310A | ⚠️ warunkowo | Host validates a serial-number based checksum. Modules are programmed to order for this host (lead time approx. 72 h). One hardware revision cannot be coded for JL310A because the checksum cannot be computed; that revision is flagged incompatible in the register (row 60558). |
| Ciena | XCVR-Q10V31 | ✅ kompatybilny | Confirmed by field test on Ciena 5120, see T-2024-11-00-0002. |
| Ciena | XCVR-Q10V01 | ❌ niekompatybilny | Fails on Ciena 5120 with this coding, see T-2024-11-00-0003. Use XCVR-Q10V31 coding instead. |
| Cisco | QSFP-100G-LR4-S | ✅ kompatybilny |  |
| Dell | 407-BCDH | ✅ kompatybilny |  |
| Dell | 407-BCDH-I | ✅ kompatybilny |  |
| Dell | QSFP28-100G-LR4 | ➖ nietestowany |  |
| Edgecore | ET7402-LR4 | ✅ kompatybilny |  |
| Edgecore | ET7402-LR4-I | ✅ kompatybilny |  |
| Emerge | - | ✅ kompatybilny | Vendor-level coding, no OEM part number assigned. |
| Extreme | 10403 | ✅ kompatybilny |  |
| Fortinet | FN-TRAN-QSFP28-LR | ✅ kompatybilny |  |
| GBC Photonics | Q28SSLOLQE010CGP | ✅ kompatybilny | Native (factory) coding. |
| H3C | JL275A | ❌ niekompatybilny | Host requires a checksum that cannot be computed for this module; link does not come up with this coding. |
| Huawei | QSFP28-100G-LR4 | ✅ kompatybilny |  |
| Huawei | 02311KNU | ✅ kompatybilny |  |
| Huawei | 02311KNU-I | ✅ kompatybilny |  |
| Huawei | 02312BSS | ✅ kompatybilny |  |
| Infinera | TOM-100G-Q-LR4 | ✅ kompatybilny | Confirmed by field test on MXP200GOTN, see T-2024-04-00-0004. |
| Intel | E100GQSFP28LRX | ➖ nietestowany |  |
| Juniper | QSFP-100G-LR4-D (740-073859) | ✅ kompatybilny |  |
| NVIDIA / Mellanox | MMA1L10-CR | ✅ kompatybilny |  |
| MikroTik | Q28+31DLC10D | ➖ nietestowany |  |
| Nokia | 3HE10550AA | ✅ kompatybilny |  |
| Nokia | 3AL82074AA | ✅ kompatybilny |  |
| Nokia | 3FE73400AA | ✅ kompatybilny | Confirmed by field test in a 7360 ISAM FANT card, see T-2025-00-00-0005. |
| Palo Alto Networks | PAN-QSFP28-100GBASE-LR4 | ➖ nietestowany | Register note: not confirmed to work. |
| UfiSpace | - | ✅ kompatybilny | Vendor-level coding, no OEM part number assigned. |

## Numery części OEM: 100GBASE-LR4 QSFP28

OEM part numbers marketed for 100GBASE-LR4 QSFP28 (4 x 25G LAN-WDM, 10 km SMF, LC duplex) and their nearest variants. relation=equivalent means the same IEEE PMD and reach; relation=variant means a different PMD, reach or temperature range and is listed to prevent wrong substitutions. See also data/oem-modules/100gbase-lr4-otu4-qsfp28.json, the same PMD class bound to the dual-rate Q28DSLOLQE010CGP. Four part numbers appear in both files with different coding status: this one rests on a coding register snapshot, that one on a product page list. **Scope:** every coding_status in this file comes from the GBC Photonics coding register for Q28SSLOLQE010CGP, the EML variant, and applies to that part only. A second GBC part exists for this PMD — Q28SSLOLQD010CGP, the DFB/DML variant added in release 0.55.0, identical in the part number but for position 10 — and its coding comes from a published list of nineteen rows, not from the register. It is deliberately not added to gbc_modules here: none of these gradings is evidenced for it, and two of them are incompatible findings that a published list cannot express.

| Producent hosta | Numer części OEM | Relacja | Kodowanie | Karta katalogowa | Uwagi |
|---|---|---|---|---|---|
| Alcatel-Lucent | QSFP-100G-LR4 (903878-90) | odpowiednik | ✅ kompatybilny | - | part number known only from the coding register; OEM datasheet not yet linked |
| Allied Telesis | AT-QSFP28-LR4 | odpowiednik | · brak kodowania w rejestrze | - | no coding for this exact part number in the register |
| Arista | QSFP-100G-LR | wariant | · brak kodowania w rejestrze | - | 100GBASE-LR single-lambda PAM4 (IEEE 802.3cu), not LR4; no coding for this exact part number in the register |
| Arista | QSFP-100G-LR4 | odpowiednik | ✅ kompatybilny | - |  |
| Arista | QSFP-100G-LRL4 | wariant | · brak kodowania w rejestrze | - | LR4 lite (2 km class), lower power budget; no coding for this exact part number in the register |
| Arista | QSFP-100G-PLR4 | wariant | · brak kodowania w rejestrze | - | 100GBASE-PSM4/PLR4 style parallel SMF (MPO), different optics; no coding for this exact part number in the register |
| Arista | QSFP-100G-PLRL4 | wariant | · brak kodowania w rejestrze | - | 100GBASE-PSM4/PLR4 style parallel SMF (MPO), different optics; no coding for this exact part number in the register |
| Aruba (HPE) | JL310A | odpowiednik | ⚠️ warunkowo | [Karta katalogowa](https://web.archive.org/web/20260311112401/https://arubanetworking.hpe.com/techdocs/Switches/xcvrs/PDF/AOS-S%20and%20AOS-CX%20Transceiver%20Guide.pdf) |  |
| Brocade | 100G-QSFP28-LR4 | odpowiednik | · brak kodowania w rejestrze | - | no coding for this exact part number in the register |
| Brocade | 100G-QSFP28-LR4L | wariant | · brak kodowania w rejestrze | - | LR4 lite (2 km class), lower power budget; no coding for this exact part number in the register |
| Ciena | XCVR-Q10V01 | odpowiednik | ❌ niekompatybilny | - | part number known only from the coding register; OEM datasheet not yet linked |
| Ciena | XCVR-Q10V31 | odpowiednik | ✅ kompatybilny | - | part number known only from the coding register; OEM datasheet not yet linked |
| Cisco | QSFP-100G-LR | wariant | · brak kodowania w rejestrze | - | 100GBASE-LR single-lambda PAM4 (IEEE 802.3cu), not LR4; no coding for this exact part number in the register |
| Cisco | QSFP-100G-LR-S | wariant | · brak kodowania w rejestrze | - | 100GBASE-LR single-lambda PAM4 (IEEE 802.3cu), not LR4; no coding for this exact part number in the LR4 register; coding for it is recorded on the single-lambda module Q28SSLOBSE010CGP, see data/oem-modules/100g-lr1-qsfp28.json |
| Cisco | QSFP-100G-LR4 | odpowiednik | · brak kodowania w rejestrze | - | no coding for this exact part number in the register |
| Cisco | QSFP-100G-LR4-I | wariant | · brak kodowania w rejestrze | - | industrial temperature range version (-40 to 85 C); this module is 0 to 70 C; no coding for this exact part number in the register |
| Cisco | QSFP-100G-LR4-S | odpowiednik | ✅ kompatybilny | - |  |
| Dell | 407-BCDH | odpowiednik | ✅ kompatybilny | - | part number known only from the coding register; OEM datasheet not yet linked |
| Dell | 407-BCDH-I | wariant | ✅ kompatybilny | - | industrial temperature range version (-40 to 85 C); this module is 0 to 70 C; part number known only from the coding register; OEM datasheet not yet linked |
| Dell | QSFP28-100G-LR4 | odpowiednik | ➖ nietestowany | - | part number known only from the coding register; OEM datasheet not yet linked |
| Edgecore | ET7402-LR4 | odpowiednik | ✅ kompatybilny | [Karta katalogowa](https://www.edge-core.com/products/transceivers-switch/) |  |
| Edgecore | ET7402-LR4-I | wariant | ✅ kompatybilny | - | industrial temperature range version (-40 to 85 C); this module is 0 to 70 C; part number known only from the coding register; OEM datasheet not yet linked |
| Extreme | 10403 | odpowiednik | ✅ kompatybilny | - | part number known only from the coding register; OEM datasheet not yet linked |
| Fortinet | FN-TRAN-QSFP28-LR | odpowiednik | ✅ kompatybilny | - | part number known only from the coding register; OEM datasheet not yet linked |
| H3C | JL275A | odpowiednik | ❌ niekompatybilny | - | part number known only from the coding register; OEM datasheet not yet linked |
| H3C | QSFP-100G-LR4-WDM1300 | odpowiednik | · brak kodowania w rejestrze | [Karta katalogowa](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | no coding for this exact part number in the register |
| H3C | QSFP-100G-LR4-WDM1300-A | odpowiednik | · brak kodowania w rejestrze | [Karta katalogowa](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | no coding for this exact part number in the register |
| H3C | QSFP-100G-LR4L-WDM1300 | wariant | · brak kodowania w rejestrze | [Karta katalogowa](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | LR4 lite (2 km class), lower power budget; no coding for this exact part number in the register |
| Huawei | 02311KNU | odpowiednik | ✅ kompatybilny | - | part number known only from the coding register; OEM datasheet not yet linked |
| Huawei | 02311KNU-I | wariant | ✅ kompatybilny | - | industrial temperature range version (-40 to 85 C); this module is 0 to 70 C; part number known only from the coding register; OEM datasheet not yet linked |
| Huawei | 02312BSS | odpowiednik | ✅ kompatybilny | - | part number known only from the coding register; OEM datasheet not yet linked |
| Huawei | QSFP28-100G-LR4 | odpowiednik | ✅ kompatybilny | - |  |
| Infinera | TOM-100G-Q-LR4 | odpowiednik | ✅ kompatybilny | - | part number known only from the coding register; OEM datasheet not yet linked |
| Intel | E100GQSFP28LRX | odpowiednik | ➖ nietestowany | - | part number known only from the coding register; OEM datasheet not yet linked |
| Juniper | QSFP-100G-LR | wariant | · brak kodowania w rejestrze | - | 100GBASE-LR single-lambda PAM4 (IEEE 802.3cu), not LR4; no coding for this exact part number in the register |
| Juniper | QSFP-100G-LR4-C | odpowiednik | · brak kodowania w rejestrze | - | no coding for this exact part number in the register |
| Juniper | QSFP-100G-LR4-D (740-073859) | odpowiednik | ✅ kompatybilny | - | part number known only from the coding register; OEM datasheet not yet linked The dual-rate module lists this same part the other way round, as "740-073859 (QSFP-100G-LR4-D)". Each list is transcribed as printed, so the two spellings index differently and do not match automatically. |
| Juniper | QSFP-100G-LR4-T2 | wariant | · brak kodowania w rejestrze | - | vendor temperature/tier suffix, confirm before substituting; no coding for this exact part number in the register |
| Juniper | QSFP-100GBASE-LR4 | odpowiednik | · brak kodowania w rejestrze | - | no coding for this exact part number in the register |
| MikroTik | Q28+31DLC10D | odpowiednik | ➖ nietestowany | - | part number known only from the coding register; OEM datasheet not yet linked |
| Nokia | 3AL82074AA | odpowiednik | ✅ kompatybilny | - | part number known only from the coding register; OEM datasheet not yet linked |
| Nokia | 3FE73400AA | odpowiednik | ✅ kompatybilny | - | part number known only from the coding register; OEM datasheet not yet linked |
| Nokia | 3HE10550AA | odpowiednik | ✅ kompatybilny | - | part number known only from the coding register; OEM datasheet not yet linked |
| NVIDIA / Mellanox | MMA1L10-CR | odpowiednik | ✅ kompatybilny | - | part number known only from the coding register; OEM datasheet not yet linked |
| Palo Alto Networks | PAN-QSFP28-100GBASE-LR4 | odpowiednik | ➖ nietestowany | - | part number known only from the coding register; OEM datasheet not yet linked |
| Zyxel | QSFP100G-LR4 | odpowiednik | · brak kodowania w rejestrze | [Karta katalogowa](https://www.zyxel.com/global/en/products/switch/fiber-transceiver-accessories-fiber-accessory/specifications) | no coding for this exact part number in the register |

## Modele hostów z pasującymi portami

Models whose device-type definition lists 100gbase-x-qsfp28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Producent hosta | Kodowanie | Modele | Porty | Testowane |
|---|---|---|---|---|
| [Alcatel-Lucent](../hosts/alcatel-lucent.md) | ✅ kompatybilny | 2 | 8 | - |
| [Arista](../hosts/arista.md) | ✅ kompatybilny | 143 | 2963 | [T-2024-07-19-0001](../../../data/tests/2024/07/T-2024-07-19-0001.json) |
| [HPE / Aruba](../hosts/hpe-aruba.md) | ⚠️ warunkowo | 22 | 174 | - |
| [Ciena](../hosts/ciena.md) | ✅ kompatybilny | 7 | 70 | [T-2024-11-00-0002](../../../data/tests/2024/11/T-2024-11-00-0002.json), [T-2024-11-00-0003](../../../data/tests/2024/11/T-2024-11-00-0003.json) |
| [Cisco](../hosts/cisco.md) | ✅ kompatybilny | 54 | 814 | - |
| [Dell](../hosts/dell.md) | ✅ kompatybilny | 11 | 99 | - |
| [Edgecore](../hosts/edgecore.md) | ✅ kompatybilny | 8 | 82 | - |
| [Extreme Networks](../hosts/extreme.md) | ✅ kompatybilny | 34 | 336 | - |
| [Fortinet](../hosts/fortinet.md) | ✅ kompatybilny | 15 | 126 | - |
| [Huawei](../hosts/huawei.md) | ✅ kompatybilny | 20 | 192 | - |
| [Infinera](../hosts/infinera.md) | ✅ kompatybilny | 1 | 12 | [T-2024-04-00-0004](../../../data/tests/2024/04/T-2024-04-00-0004.json) |
| [Juniper](../hosts/juniper.md) | ✅ kompatybilny | 86 | 1826 | - |
| [MikroTik](../hosts/mikrotik.md) | ➖ nietestowany | 6 | 28 | - |
| [NVIDIA / Mellanox](../hosts/nvidia-mellanox.md) | ✅ kompatybilny | 10 | 248 | - |
| [Nokia](../hosts/nokia.md) | ✅ kompatybilny | 8 | 246 | [T-2025-00-00-0005](../../../data/tests/2025/T-2025-00-00-0005.json) |
| [Palo Alto Networks](../hosts/palo-alto.md) | ➖ nietestowany | 19 | 86 | - |
| [UfiSpace](../hosts/ufispace.md) | ✅ kompatybilny | 4 | 67 | - |

## Rekordy testów

| Test | Platforma | Firmware | Kodowanie | Wynik | DDM | Data | Źródło |
|---|---|---|---|---|---|---|---|
| [T-2024-04-00-0004](../../../data/tests/2024/04/T-2024-04-00-0004.json) | Infinera MXP200GOTN | n/r | infinera | ✅ pass | n/r | 2024-04 | field-report (reviewed) |
| [T-2024-07-19-0001](../../../data/tests/2024/07/T-2024-07-19-0001.json) | Arista (model not recorded) | n/r | arista | ✅ pass | n/r | 2024-07-19 | field-report (reviewed) |
| [T-2024-11-00-0002](../../../data/tests/2024/11/T-2024-11-00-0002.json) | Ciena 5120 | n/r | ciena | ✅ pass | n/r | 2024-11 | field-report (reviewed) |
| [T-2024-11-00-0003](../../../data/tests/2024/11/T-2024-11-00-0003.json) | Ciena 5120 | n/r | ciena | ❌ fail | n/r | 2024-11 | field-report (reviewed) |
| [T-2025-00-00-0005](../../../data/tests/2025/T-2025-00-00-0005.json) | Nokia FANT network termination card | n/r | nokia | ✅ pass | n/r | 2025 | field-report (reviewed) |
