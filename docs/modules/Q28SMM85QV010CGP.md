# Q28SMM85QV010CGP - GBC Photonics QSFP28 100GBASE-SR4

QSFP28 SR4 850nm 100m MPO SINGLE RATE 100GbE Multi Mode VCSEL+PIN

- Source: [`data/modules/Q28SMM85QV010CGP.json`](../../data/modules/Q28SMM85QV010CGP.json)
- Datasheet: [v.200903.01](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-sr4-850nm-100m-mpo-single-rat-2371-100000-20582.pdf) (retrieved 2026-09-17)
- Product page: https://gbcphotonics.com/en/qsfp28-100g/1418-qsfp28-sr4.html

## Datasheet

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / QSFP28 MSA; SFF-8636 for management |
| Standard | 100GBASE-SR4 (IEEE 802.3bm Clause 95 (100GBASE-SR4)) |
| Lanes x rate | 4 x 25.78125 Gb/s (NRZ) |
| Transmitter / receiver | VCSEL array / PIN photodetector array |
| Fiber / reach | MMF (OM3, OM4) / OM3 70 m, OM4 100 m |
| Connector | MPO |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 2.5 W |
| Wavelength lane_all | min 840, typ 850, max 860 nm |
| TX launch_power_per_lane_dbm | min -8.4, max 2.4 |
| TX launch_power_note | Datasheet note 1 reads 'The optical power is launched into OM3 SMF'. OM3 is multimode; SMF is single-mode. The two cannot both be true and the note is transcribed here as printed rather than corrected. |
| TX center_wavelength_nm | min 840, typ 850, max 860 |
| TX extinction_ratio_db_min | 2 |
| TX extinction_ratio_note | Measured with PRBS 2^31-1 at 25.78125 Gbps. |
| TX spectral_width_rms_nm_max | 0.6 |
| TX tdp_db_max | 4.3 |
| TX optical_return_loss_tolerance_db_max | 12 |
| TX eye_diagram | IEEE Std 802.3bm compatible |
| RX center_wavelength_nm | min 840, typ 850, max 860 |
| RX sensitivity_avg_dbm_max_fec | -11.0 |
| RX sensitivity_avg_dbm_max_uncoded | -7.5 |
| RX sensitivity_note | Both figures are average received power, PRBS 2^31-1 at 25.78125 Gb/s. -11 dBm holds at BER < 5E-5, which is the pre-FEC error rate the RS-FEC sublayer corrects. -7.5 dBm holds at BER < 1E-12, which is the uncoded requirement. |
| RX overload_avg_dbm_min | 2.5 |
| RX damage_threshold_dbm_min | 3.4 |
| RX optical_reflectance_db_max | -12 |
| RX los_assert_dbm_min | -30 |
| RX los_deassert_dbm_max | -11.5 |
| RX los_hysteresis_db_min | 0.5 |

## Derived values (calculated, not measured)

| Value | Result | Basis |
|---|---|---|
| fec_link_budget_db | 2.6 | tx.launch_power_per_lane_dbm.min - rx.sensitivity_avg_dbm_max_fec = -8.4 - (-11.0) |
| uncoded_link_budget_db | -0.9 | tx.launch_power_per_lane_dbm.min - rx.sensitivity_avg_dbm_max_uncoded = -8.4 - (-7.5). Negative: at the worst-case end of the launch window the link does not close at all without RS-FEC, before any fibre or connector loss is counted. |
| ieee_channel_insertion_loss_db |  | IEEE 802.3bm Clause 95 states the channel insertion loss allowance for OM3 and OM4 separately. No copy of the standard is held here, so the figures are left null rather than filled from memory. |

## Measured batches

No measured batches published yet. Values below are datasheet limits.

## Coding compatibility register

Source: GBC Photonics coding/compatibility register maintained by the vendor engineering team. Status meanings: compatible = coding released and in use; conditional = works with a documented restriction; untested = coding exists, no lab or field confirmation; incompatible = confirmed not to work. Rows marked vendor-published-list come from the vendor product page and have no register row behind them. Snapshot 2026-07-03.

| Host vendor | OEM part number | Status | Notes |
|---|---|---|---|
| Arista | QSFP-100G-SR4 | ✅ compatible | The register also carries an incompatible entry for another hardware or coding series of this part. |
| Aruba (HPE) | 845966-B21 | ❌ incompatible | Host requires a checksum that cannot be computed for this module. |
| Aruba (HPE) | JL309A | ⚠️ conditional | Host validates a serial-number based checksum. Modules are programmed to order for this host (lead time approx. 72 h); confirm availability before ordering. The register also carries an incompatible entry for another hardware or coding series of this part. |
| Broadcom | - | ✅ compatible |  |
| Brocade | 100G-QSFP28-SR4 | ✅ compatible |  |
| Cisco | QSFP-100G-SM-SR | ➖ untested | The register also carries an incompatible entry for another hardware or coding series of this part. |
| Cisco | QSFP-100G-SR4-S | ✅ compatible | The register also carries an incompatible entry for another hardware or coding series of this part. |
| Dell | - | ❌ incompatible | Confirmed incompatible in the register; no reason recorded. |
| Dell | QSFP28-100G-SR4 | ✅ compatible | Reported working at a customer site (GPL hardware series). The register also carries an incompatible entry for another hardware or coding series of this part. |
| ECI | OTR100Q28-SR4 | ✅ compatible |  |
| Edgecore | ET7402-SR4 | ✅ compatible | Tested on Edgecore AS9716-32D with both GPL and GPH hardware series; both link up. The register also carries an incompatible entry for another hardware or coding series of this part. |
| Emerge | - | ✅ compatible |  |
| Extreme | 100G-QSFP28-SR4-I | ✅ compatible | Works on Extreme X690, X695 and X870 after upgrading EXOS to 32.6.x or 32.7.x; identification is incomplete but the link works. The register also carries an incompatible entry for another hardware or coding series of this part. |
| GBC Photonics | Q28SMM85QV010CGP | ✅ compatible | Native (factory) coding. |
| H3C | JL274A | ❌ incompatible | Host requires a checksum that cannot be computed for this module. |
| Huawei | 02311GBW | ✅ compatible | Status set on the basis of a compatibility document supplied by the customer's engineer (2022). |
| Huawei | 02313URQ | ✅ compatible |  |
| Infinera | TOM-100G-Q-SR4 | ✅ compatible | The register also carries an incompatible entry for another hardware or coding series of this part. |
| Ixia | QSFP28-SR4-XCVR | ➖ untested |  |
| Juniper | JNP-QSFP-100G-SR4 | ✅ compatible | Status set on the basis of a compatibility document supplied by the customer's engineer (2022). The register also carries an incompatible entry for another hardware or coding series of this part. |
| Juniper | QSFP-100GBASE-SR4 | ✅ compatible | Status set on the basis of a compatibility document supplied by the customer's engineer (2022). The register also carries an incompatible entry for another hardware or coding series of this part. |
| Nokia | 1AB474800004 | ✅ compatible |  |
| NVIDIA / Mellanox | MMA1B00-C100D | ✅ compatible | The register also carries an incompatible entry for another hardware or coding series of this part. |
| Palo Alto Networks | PAN-QSFP28-100GBASE-SR4 | ➖ untested |  |
| Supermicro | TRX-100GbE-SR4-FIN | ➖ untested |  |
| UfiSpace | - | ✅ compatible | Tested at a customer site: hardware series GPH23 works; earlier series GPH21 showed link flapping. |
| ZTE | 033030600022 | ➖ untested |  |

## OEM part numbers: 100GBASE-SR4 QSFP28

OEM part numbers marketed for 100GBASE-SR4 QSFP28 (4 x 25G parallel, 850 nm VCSEL, MPO, 70 m OM3 / 100 m OM4, RS-FEC required) and their nearest variants. relation=equivalent means the same IEEE PMD and reach; relation=variant means a different PMD, reach or temperature range and is listed to prevent wrong substitutions. Broadcom, Emerge and UfiSpace appear in the coding register for this module with no part number of their own and so have no row here.

| Host vendor | OEM part number | Relation | Coding | Datasheet | Notes |
|---|---|---|---|---|---|
| Alcatel-Lucent Enterprise | QSFP-100G-SR4 | equivalent | · no coding in register | [Datasheet](https://www.al-enterprise.com/-/media/assets/internet/documents/omniswitch-aos-release-810r1-transceivers-user-guide-rev-a-en.pdf) | no coding for this exact part number in the register |
| Allied Telesis | AT-QSFP28-SR4 | equivalent | · no coding in register | - | no coding for this exact part number in the register |
| Arista | QSFP-100G-SR4 | equivalent | ✅ compatible | - |  |
| Arista | QSFP-100G-SR4-E | variant | · no coding in register | - | vendor suffix (extended); confirm before substituting; no coding for this exact part number in the register |
| Arista | QSFP-100G-XSR4 | variant | · no coding in register | - | extended-reach SR4 (300 m class); different optics; no coding for this exact part number in the register |
| Aruba (HPE) | 845966-B21 | equivalent | ❌ incompatible | - | part number known only from the coding register; OEM datasheet not yet linked |
| Aruba (HPE) | JL309A | equivalent | ⚠️ conditional | - |  |
| Brocade | 100G-QSFP28-SR4 | equivalent | ✅ compatible | - |  |
| Cisco | QSFP-100G-SM-SR | equivalent | ➖ untested | - | part number known only from the coding register; OEM datasheet not yet linked |
| Cisco | QSFP-100G-SR4 | equivalent | · no coding in register | - | no coding for this exact part number in the register |
| Cisco | QSFP-100G-SR4-S | equivalent | ✅ compatible | - |  |
| Dell | QSFP28-100G-SR4 | equivalent | ✅ compatible | - |  |
| ECI | OTR100Q28-SR4 | equivalent | ✅ compatible | - |  |
| Edgecore | ET7402-SR4 | equivalent | ✅ compatible | [Datasheet](https://www.edge-core.com/products/transceivers-switch/) |  |
| Extreme | 100G-QSFP28-SR4-I | variant | ✅ compatible | - | industrial temperature range version (-40 to 85 C); this module is 0 to 70 C |
| H3C | JL274A | equivalent | ❌ incompatible | - | part number known only from the coding register; OEM datasheet not yet linked |
| H3C | QSFP-100G-SR4-MM850 | equivalent | · no coding in register | [Datasheet](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | no coding for this exact part number in the register |
| H3C | QSFP-100G-SR4-MM850-A | equivalent | · no coding in register | [Datasheet](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | H3C alternate-source suffix of the same part; no coding for this exact part number in the register |
| H3C | QSFP-100G-SR4-MM850-B-CM | equivalent | · no coding in register | [Datasheet](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | H3C alternate-source suffix of the same part; no coding for this exact part number in the register |
| H3C | QSFP-100G-SR4-MM850-CM | equivalent | · no coding in register | [Datasheet](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | H3C alternate-source suffix of the same part; no coding for this exact part number in the register |
| H3C | QSFP-100G-SR4-MM850-H | equivalent | · no coding in register | [Datasheet](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | H3C alternate-source suffix of the same part; no coding for this exact part number in the register |
| H3C | QSFP-100G-eSR4-MM850 | variant | · no coding in register | [Datasheet](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | extended-reach SR4 (300 m class); different optics; no coding for this exact part number in the register |
| Huawei | 02311GBW | equivalent | ✅ compatible | - |  |
| Huawei | 02313URQ | equivalent | ✅ compatible | - |  |
| Huawei | QSFP28-100G-SR4 | equivalent | · no coding in register | - | no coding for this exact part number in the register |
| Infinera | TOM-100G-Q-SR4 | equivalent | ✅ compatible | - |  |
| Ixia | QSFP28-SR4-XCVR | equivalent | ➖ untested | - | part number known only from the coding register; OEM datasheet not yet linked |
| Juniper | 740-061405 (JNP-QSFP-100G-SR4) | equivalent | · no coding in register | - | no coding for this exact part number in the register |
| Juniper | QSFP-100G-SR4-C | equivalent | · no coding in register | - | no coding for this exact part number in the register |
| Juniper | QSFP-100G-SR4-T2 | variant | · no coding in register | - | vendor temperature/tier suffix, confirm before substituting; no coding for this exact part number in the register |
| Juniper | QSFP-100GBASE-SR4 | equivalent | ✅ compatible | - |  |
| Nokia | 1AB474800004 | equivalent | ✅ compatible | - |  |
| NVIDIA / Mellanox | MMA1B00-C100D | equivalent | ✅ compatible | - |  |
| Palo Alto Networks | PAN-QSFP28-100GBASE-SR4 | equivalent | ➖ untested | - | part number known only from the coding register; OEM datasheet not yet linked |
| Supermicro | TRX-100GbE-SR4-FIN | equivalent | ➖ untested | - | part number known only from the coding register; OEM datasheet not yet linked |
| ZTE | 033030600022 | equivalent | ➖ untested | - | part number known only from the coding register; OEM datasheet not yet linked |
| Zyxel | QSFP100G-SR4 | equivalent | · no coding in register | [Datasheet](https://www.zyxel.com/global/en/products/switch/fiber-transceiver-accessories-fiber-accessory/specifications) | no coding for this exact part number in the register |

## Host models with matching ports

Models whose device-type definition lists 100gbase-x-qsfp28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Host vendor | Coding | Models | Ports | Tested |
|---|---|---|---|---|
| [Arista](../hosts/arista.md) | ✅ compatible | 143 | 2963 | - |
| [HPE / Aruba](../hosts/hpe-aruba.md) | ⚠️ conditional | 22 | 174 | - |
| [Cisco](../hosts/cisco.md) | ✅ compatible | 54 | 814 | - |
| [Dell](../hosts/dell.md) | ✅ compatible | 11 | 99 | - |
| [Edgecore](../hosts/edgecore.md) | ✅ compatible | 8 | 82 | - |
| [Extreme Networks](../hosts/extreme.md) | ✅ compatible | 34 | 336 | - |
| [Huawei](../hosts/huawei.md) | ✅ compatible | 20 | 192 | - |
| [Infinera](../hosts/infinera.md) | ✅ compatible | 1 | 12 | - |
| [Juniper](../hosts/juniper.md) | ✅ compatible | 86 | 1826 | - |
| [NVIDIA / Mellanox](../hosts/nvidia-mellanox.md) | ✅ compatible | 10 | 248 | - |
| [Nokia](../hosts/nokia.md) | ✅ compatible | 8 | 246 | - |
| [Palo Alto Networks](../hosts/palo-alto.md) | ➖ untested | 19 | 86 | - |
| [UfiSpace](../hosts/ufispace.md) | ✅ compatible | 4 | 67 | - |

## Test records

-
