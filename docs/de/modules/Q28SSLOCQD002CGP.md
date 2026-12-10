# Q28SSLOCQD002CGP - GBC Photonics QSFP28 100G-CWDM4

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 CWDM4 2km LC SINGLE RATE 100GbE Single Mode DML+PIN gen.2

- Quelle: [`data/modules/Q28SSLOCQD002CGP.json`](../../../data/modules/Q28SSLOCQD002CGP.json)
- Datenblatt: [v.200903.02](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-cwdm4-2km-lc-single-rate-100g-13958-100000-22330.pdf) (retrieved 2026-09-17)
- [Produktseite · GBC Photonics](https://gbcphotonics.com/en/qsfp28-100g/1503-qsfp28-cwdm4.html)

## Datenblatt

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

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_db | 6.0 | tx.oma_per_lane_dbm.min - rx.sensitivity_oma_per_lane_dbm_max = -4.0 - (-10.0) |
| stressed_oma_link_budget_db | 3.3 | tx.oma_per_lane_dbm.min - rx.stressed_sensitivity_oma_per_lane_dbm_max = -4.0 - (-7.3) |
| msa_channel_insertion_loss_db |  | The CWDM4 MSA channel insertion loss allocation is not stated in this datasheet and no copy of the MSA document is held here. Left null rather than filled from memory. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: GBC Photonics coding/compatibility register maintained by the vendor engineering team. Status meanings: compatible = coding released and in use; conditional = works with a documented restriction; untested = coding exists, no lab or field confirmation; incompatible = confirmed not to work. Rows marked vendor-published-list come from the vendor product page and have no register row behind them. Snapshot 2026-07-03.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| Alcatel-Lucent | QSFP-100G-CWDM4 (903877-90) | ✅ kompatibel |  |
| Arista | QSFP-100G-CWDM4 | ✅ kompatibel |  |
| Aruba (HPE) | R0Z30A | ➖ nicht getestet | The product page prints this as ROZ30A with a letter O. The Aruba part number uses a zero. Listed on the vendor product page; no entry in the coding register. |
| Aruba (HPE) | ROZ30A | ⚠️ bedingt kompatibel | Host requires a checksum that cannot be computed for this module. Host validates a serial-number based checksum. Modules are programmed to order for this host (lead time approx. 72 h); confirm availability before ordering. The register also carries an incompatible entry for another hardware or coding series of this part. |
| Ciena | 160-9403-900 | ✅ kompatibel |  |
| Cisco | - | ❌ inkompatibel | Confirmed incompatible in the register; no reason recorded. |
| Cisco | QSFP-100G-CWDM4-S | ⚠️ bedingt kompatibel | Dedicated CWDM4 coding does not work on Cisco Nexus 9300; Cisco LR4 coding is recommended on that host. |
| Dell | QSFP-100G-CWDM4 | ⚠️ bedingt kompatibel | Depending on the host, the module may identify as a type other than CWDM4. Coding built from the module EEPROM with a standard Dell LR4 identification entry; depending on the host the module may identify as a type other than CWDM4. Depending on the host, the module may identify as a type other than CWDM4. |
| Edgecore | - | ✅ kompatibel | Tested on Edgecore AS7326-56X; compatibility confirmed. |
| Extreme | 100G-QSFP28-CWDM4-2KM | ✅ kompatibel | Confirmed by tests at a telecom operator's lab (week 7, 2023) on Extreme X690, see T-2023-02-00-0006. The modules also work as stacking-port interfaces of a V400 stack on X690 in alternative mode (configure stacking-support stack-ports all selection native V400 alternative). On X690/X695/X870 EXOS 32.6.x or 32.7.x is required; identification is incomplete but the link works. Works on Extreme X690, X695 and X870 after upgrading EXOS to 32.6.x or 32.7.x; identification is incomplete but the link works. |
| Fortinet | FN-TRAN-QSFP28-CWDM4 | ✅ kompatibel |  |
| GBC Photonics | Q28SSLOCQD002CGP | ✅ kompatibel | Native (factory) coding. |
| H3C | - | ❌ inkompatibel | Host requires a checksum that cannot be computed for this module. |
| Huawei | 02311MNN | ✅ kompatibel | Status set on the basis of a compatibility document supplied by the customer's engineer (2022). |
| Infinera | TOM-100G-Q-CWDM4 | ✅ kompatibel | Field test, internal ref WP/24/08/0037 (2024-08), see T-2024-08-00-0009. |
| Juniper | JNP-QSFP-100G-CWDM (740-061408) | ✅ kompatibel | Confirmed by a report that GPH-series modules deployed at a hosting provider work. |
| MikroTik | Q28+IRDLC2D | ✅ kompatibel |  |
| Nokia | - | ⚠️ bedingt kompatibel | On Nokia IXR/SR routers FEC could not be enabled on the module; link without FEC only. See T-2022-09-00-0010. |
| NVIDIA / Mellanox | MMA1L30-CM | ➖ nicht getestet |  |

## OEM-Teilenummern: 100G-CWDM4 QSFP28

OEM part numbers marketed for 100G CWDM4 QSFP28 (4 x 25G CWDM, 1271/1291/1311/1331 nm, 2 km SMF, LC duplex, host FEC required). CWDM4 is an MSA, not an IEEE 802.3 PMD, so relation=equivalent here means the same CWDM4 MSA optical interface and reach. relation=variant means a different PMD, reach or temperature range and is listed to prevent wrong substitutions. Note that LR4 and CWDM4 are frequently confused in marketing copy: they share neither the wavelength grid nor the reach. GBC Photonics' own Ethernet Line datasheet for Q28SSLOCQD002CGE makes exactly that mistake in its ordering row, calling a 2 km CWDM part LR4. **Scope of this file:** every coding_status below comes from the GBC Photonics coding register for Q28SSLOCQD002CGP, the gen.2 part, and applies to that part only. A second GBC part for this interface exists on the Ethernet Line — Q28SSLOCQD002CGE, added in release 0.50.0, identical in the part number but for the final GP/GE — and its published list has a single row. It is deliberately not added to gbc_modules here, because none of these statuses is evidenced for it.

| Hersteller des Hosts | OEM-Teilenummer | Beziehung | Kodierung | Datenblatt | Anmerkungen |
|---|---|---|---|---|---|
| Alcatel-Lucent | QSFP-100G-CWDM4 (903877-90) | gleichwertig | ✅ kompatibel | - |  |
| Arista | QSFP-100G-CWDM4 | gleichwertig | ✅ kompatibel | - |  |
| Arista | QSFP-100G-XCWDM4100GBASE-XCWDM4 | Variante | · keine Kodierung im Register | - | extended CWDM4 (10 km class); different power budget; no coding for this exact part number in the register |
| Aruba (HPE) | R0Z30A | gleichwertig | ➖ nicht getestet | - |  |
| Aruba (HPE) | ROZ30A | gleichwertig | ⚠️ bedingt kompatibel | - | part number known only from the coding register; OEM datasheet not yet linked |
| Brocade | 100G-QSFP28-CWDM4 | gleichwertig | · keine Kodierung im Register | - | no coding for this exact part number in the register |
| Ciena | 160-9403-900 | gleichwertig | ✅ kompatibel | - |  |
| Cisco | QSFP-100G-CWDM4-S | gleichwertig | ⚠️ bedingt kompatibel | - |  |
| Dell | QSFP-100G-CWDM4 | gleichwertig | ⚠️ bedingt kompatibel | - |  |
| Edgecore | ET7402-CWDM4 | gleichwertig | · keine Kodierung im Register | [Datenblatt](https://www.edge-core.com/products/transceivers-switch/) | no coding for this exact part number in the register |
| Extreme | 100G-QSFP28-CWDM4-2KM | gleichwertig | ✅ kompatibel | - |  |
| Fortinet | FN-TRAN-QSFP28-CWDM4 | gleichwertig | ✅ kompatibel | - |  |
| H3C | QSFP-100G-CWDM4-SM1300-A | gleichwertig | · keine Kodierung im Register | [Datenblatt](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | H3C alternate-source suffix of the same part; no coding for this exact part number in the register |
| Huawei | 02311MNN | gleichwertig | ✅ kompatibel | - |  |
| Huawei | QSFP-100G-CWDM4 | gleichwertig | · keine Kodierung im Register | - | no coding for this exact part number in the register |
| Infinera | TOM-100G-Q-CWDM4 | gleichwertig | ✅ kompatibel | - |  |
| Juniper | JNP-QSFP-100G-CWDM | gleichwertig | ✅ kompatibel | - |  |
| Juniper | QSFP-100G-CWDM-C | Variante | · keine Kodierung im Register | - | vendor suffix (temperature/tier), confirm before substituting; no coding for this exact part number in the register |
| Juniper | QSFP-100G-CWDM-T2 | Variante | · keine Kodierung im Register | - | vendor suffix (temperature/tier), confirm before substituting; no coding for this exact part number in the register |
| Juniper | QSFP-100G-CWDM4-IT | Variante | · keine Kodierung im Register | - | industrial temperature range version; this module is 0 to 70 C; no coding for this exact part number in the register |
| Juniper | QSFP-100GBASE-CWDM | gleichwertig | · keine Kodierung im Register | - | no coding for this exact part number in the register |
| MikroTik | Q28+IRDLC2D | gleichwertig | ✅ kompatibel | - |  |
| NVIDIA / Mellanox | MMA1L30-CM | gleichwertig | ➖ nicht getestet | - | part number known only from the coding register; OEM datasheet not yet linked |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100gbase-x-qsfp28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Alcatel-Lucent](../hosts/alcatel-lucent.md) | ✅ kompatibel | 2 | 8 | - |
| [Arista](../hosts/arista.md) | ✅ kompatibel | 143 | 2963 | - |
| [HPE / Aruba](../hosts/hpe-aruba.md) | ⚠️ bedingt kompatibel | 22 | 174 | - |
| [Ciena](../hosts/ciena.md) | ✅ kompatibel | 7 | 70 | - |
| [Cisco](../hosts/cisco.md) | ⚠️ bedingt kompatibel | 54 | 814 | - |
| [Dell](../hosts/dell.md) | ⚠️ bedingt kompatibel | 11 | 99 | - |
| [Edgecore](../hosts/edgecore.md) | ✅ kompatibel | 8 | 82 | - |
| [Extreme Networks](../hosts/extreme.md) | ✅ kompatibel | 34 | 336 | [T-2023-02-00-0006](../../../data/tests/2023/02/T-2023-02-00-0006.json) |
| [Fortinet](../hosts/fortinet.md) | ✅ kompatibel | 15 | 126 | - |
| [Huawei](../hosts/huawei.md) | ✅ kompatibel | 20 | 192 | - |
| [Infinera](../hosts/infinera.md) | ✅ kompatibel | 1 | 12 | [T-2024-08-00-0009](../../../data/tests/2024/08/T-2024-08-00-0009.json) |
| [Juniper](../hosts/juniper.md) | ✅ kompatibel | 86 | 1826 | - |
| [MikroTik](../hosts/mikrotik.md) | ✅ kompatibel | 6 | 28 | - |
| [NVIDIA / Mellanox](../hosts/nvidia-mellanox.md) | ➖ nicht getestet | 10 | 248 | - |
| [Nokia](../hosts/nokia.md) | ⚠️ bedingt kompatibel | 8 | 246 | [T-2022-09-00-0010](../../../data/tests/2022/09/T-2022-09-00-0010.json) |

## Testprotokolle

| Test | Plattform | Firmware | Kodierung | Ergebnis | DDM | Datum | Quelle |
|---|---|---|---|---|---|---|---|
| [T-2022-09-00-0010](../../../data/tests/2022/09/T-2022-09-00-0010.json) | Nokia (model not recorded) | n/r | nokia | ⚠️ teilweise | n/r | 2022-09 | field-report (reviewed) |
| [T-2023-02-00-0006](../../../data/tests/2023/02/T-2023-02-00-0006.json) | Extreme Networks X690 (also X695, X870 per register) | EXOS 32.6.x / 32.7.x | extreme | ⚠️ teilweise | n/r | 2023-02 | field-report (reviewed) |
| [T-2024-08-00-0009](../../../data/tests/2024/08/T-2024-08-00-0009.json) | Infinera (model not recorded) | n/r | infinera | ✅ bestanden | n/r | 2024-08 | field-report (reviewed) |
