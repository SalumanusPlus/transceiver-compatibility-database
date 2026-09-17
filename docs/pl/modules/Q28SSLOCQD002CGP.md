# Q28SSLOCQD002CGP - GBC Photonics QSFP28 100G-CWDM4

> Oryginalne uwagi po angielsku. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 CWDM4 2km LC SINGLE RATE 100GbE Single Mode DML+PIN gen.2

- Źródło: [`data/modules/Q28SSLOCQD002CGP.json`](../../../data/modules/Q28SSLOCQD002CGP.json)
- Karta katalogowa: [v.200903.02](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-cwdm4-2km-lc-single-rate-100g-13958-100000-22330.pdf) (retrieved 2026-09-17)

## Karta katalogowa

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / CWDM4 MSA; QSFP28 MSA (SFF-8665 / SFF-8636) |
| Standard | 100G-CWDM4 |
| Lanes x rate | 4 x 25.78125 Gb/s (NRZ) |
| Transmitter / receiver | DML (DFB) / PIN + TIA array |
| Fiber / reach | SMF G.652 / SMF 2000 m |
| Connector | LC duplex (UPC) |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 3.5 W |
| Wavelength lane0 | min 1264.5, typ 1271.0, max 1277.5 nm |
| Wavelength lane1 | min 1284.5, typ 1291.0, max 1297.5 nm |
| Wavelength lane2 | min 1304.5, typ 1311.0, max 1317.5 nm |
| Wavelength lane3 | min 1324.5, typ 1331.0, max 1337.5 nm |
| TX total_avg_output_power_dbm_max | 8.5 |
| TX avg_launch_power_per_lane_dbm | min -6.5, max 2.5 |
| TX oma_per_lane_dbm | min -4.0, max 2.5 |
| TX oma_minus_tdp_per_lane_dbm_min | -5.0 |
| TX tdp_db_max | 3.0 |
| TX extinction_ratio_db_min | 3.5 |
| TX smsr_db_min | 30 |
| TX optical_return_loss_tolerance_db_max | 20 |
| TX reflectance_db_max | -12 |
| TX eye_mask | X1 0.31, X2 0.4, X3 0.45, Y1 0.34, Y2 0.38, Y3 0.4 |
| RX avg_receive_power_per_lane_dbm | min -11.5, max 2.5 |
| RX receive_power_oma_per_lane_dbm_max | 2.5 |
| RX sensitivity_oma_per_lane_dbm_max | -10.0 |
| RX stressed_sensitivity_oma_per_lane_dbm_max | -7.3 |
| RX damage_threshold_per_lane_dbm_min | 3.5 |
| RX optical_return_loss_db_max | -26 |
| RX vecp_db_min | 1.9 |
| RX j2_jitter_ui_min | 0.33 |
| RX j4_jitter_ui_min | 0.48 |
| RX srs_eye_mask | X1 0.39, X2 0.5, X3 0.5, Y1 0.39, Y2 0.39, Y3 0.4 |
| RX los_assert_dbm_min | -30 |
| RX los_deassert_dbm_max | -11.5 |
| RX los_hysteresis_db_min | 0.5 |
| RX note | VECP, J2 and J4 are printed in the Minimum column. For penalty and jitter figures a minimum is unusual — these are normally limits. Transcribed as printed; not silently reinterpreted. |

## Wartości wyliczone (nie zmierzone)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_db | 6.0 | tx.oma_per_lane_dbm.min - rx.sensitivity_oma_per_lane_dbm_max = -4.0 - (-10.0) |
| stressed_oma_link_budget_db | 3.3 | tx.oma_per_lane_dbm.min - rx.stressed_sensitivity_oma_per_lane_dbm_max = -4.0 - (-7.3) |
| msa_channel_insertion_loss_db |  | The CWDM4 MSA channel insertion loss allocation is not stated in this datasheet and no copy of the MSA document is held here. Left null rather than filled from memory. |

## Zmierzone partie

Brak opublikowanych pomiarów partii. Poniższe wartości to limity z karty katalogowej.

## Rejestr kompatybilności kodowań

Źródło: Compatibility list published on the Salumanus product page for this module, read 2026-09-17. This is NOT the GBC Photonics coding register snapshot used for Q28SSLOLQE010CGP: there are no register row ids behind these rows, and no lab or field confirmation is held for any of them. Every row is therefore status=untested — the published list establishes that coding exists, nothing more. Rows will be upgraded to compatible only against a register snapshot or a test record. Snapshot 2026-09-17.

| Producent hosta | Numer części OEM | Status | Uwagi |
|---|---|---|---|
| GBC Photonics | Q28SSLOCQD002CGP | ✅ kompatybilny | Native coding, factory default. |
| Alcatel-Lucent | QSFP-100G-CWDM4 (903877-90) | ➖ nietestowany |  |
| Arista | QSFP-100G-CWDM4 | ➖ nietestowany |  |
| Aruba (HPE) | R0Z30A | ➖ nietestowany | The product page prints this as ROZ30A with a letter O. The Aruba part number uses a zero. |
| Ciena | 160-9403-900 | ➖ nietestowany |  |
| Cisco | QSFP-100G-CWDM4-S | ➖ nietestowany |  |
| Dell | QSFP-100G-CWDM4 | ➖ nietestowany |  |
| Edgecore | - | ➖ nietestowany | Listed as a generic 100G QSFP28 port with no separate Edgecore part number. |
| Extreme | 100G-QSFP28-CWDM4-2KM | ➖ nietestowany |  |
| Fortinet | FN-TRAN-QSFP28-CWDM4 | ➖ nietestowany | Listed for FortiGate platforms. |
| Huawei | 02311MNN | ➖ nietestowany |  |
| Infinera | TOM-100G-Q-CWDM4 | ➖ nietestowany |  |
| Juniper | 740-061408 (JNP-QSFP-100G-CWDM) | ➖ nietestowany |  |
| MikroTik | Q28+IRDLC2D | ➖ nietestowany |  |

## Numery części OEM: 100G-CWDM4 QSFP28

OEM part numbers marketed for 100G CWDM4 QSFP28 (4 x 25G CWDM, 1271/1291/1311/1331 nm, 2 km SMF, LC duplex, host FEC required). CWDM4 is an MSA, not an IEEE 802.3 PMD, so relation=equivalent here means the same CWDM4 MSA optical interface and reach. relation=variant means a different PMD, reach or temperature range and is listed to prevent wrong substitutions. Note that LR4 and CWDM4 are frequently confused in marketing copy: they share neither the wavelength grid nor the reach.

| Producent hosta | Numer części OEM | Relacja | Kodowanie | Karta katalogowa | Uwagi |
|---|---|---|---|---|---|
| Alcatel-Lucent | QSFP-100G-CWDM4 (903877-90) | odpowiednik | ➖ nietestowany | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Arista | QSFP-100G-CWDM4 | odpowiednik | ➖ nietestowany | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Aruba (HPE) | R0Z30A | odpowiednik | ➖ nietestowany | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Ciena | 160-9403-900 | odpowiednik | ➖ nietestowany | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Cisco | QSFP-100G-CWDM4-S | odpowiednik | ➖ nietestowany | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Dell | QSFP-100G-CWDM4 | odpowiednik | ➖ nietestowany | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Extreme | 100G-QSFP28-CWDM4-2KM | odpowiednik | ➖ nietestowany | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Fortinet | FN-TRAN-QSFP28-CWDM4 | odpowiednik | ➖ nietestowany | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Huawei | 02311MNN | odpowiednik | ➖ nietestowany | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Infinera | TOM-100G-Q-CWDM4 | odpowiednik | ➖ nietestowany | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Juniper | 740-061408 (JNP-QSFP-100G-CWDM) | odpowiednik | ➖ nietestowany | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| MikroTik | Q28+IRDLC2D | odpowiednik | ➖ nietestowany | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |

## Modele hostów z pasującymi portami

Models whose device-type definition lists 100GBASE-X QSFP28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Producent hosta | Kodowanie | Modele | Porty QSFP28 | Testowane |
|---|---|---|---|---|
| [Alcatel-Lucent](../hosts/alcatel-lucent.md) | ➖ nietestowany | 2 | 8 | - |
| [Arista](../hosts/arista.md) | ➖ nietestowany | 143 | 2963 | - |
| [HPE / Aruba](../hosts/hpe-aruba.md) | ➖ nietestowany | 22 | 174 | - |
| [Ciena](../hosts/ciena.md) | ➖ nietestowany | 7 | 70 | - |
| [Cisco](../hosts/cisco.md) | ➖ nietestowany | 54 | 814 | - |
| [Dell](../hosts/dell.md) | ➖ nietestowany | 11 | 99 | - |
| [Edgecore](../hosts/edgecore.md) | ➖ nietestowany | 8 | 82 | - |
| [Extreme Networks](../hosts/extreme.md) | ➖ nietestowany | 34 | 336 | - |
| [Fortinet](../hosts/fortinet.md) | ➖ nietestowany | 15 | 126 | - |
| [Huawei](../hosts/huawei.md) | ➖ nietestowany | 20 | 192 | - |
| [Infinera](../hosts/infinera.md) | ➖ nietestowany | 1 | 12 | - |
| [Juniper](../hosts/juniper.md) | ➖ nietestowany | 86 | 1826 | - |
| [MikroTik](../hosts/mikrotik.md) | ➖ nietestowany | 6 | 28 | - |

## Rekordy testów

-
