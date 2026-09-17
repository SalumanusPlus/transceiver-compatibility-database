# Methodology

This page describes how a `lab-test` record is produced. Records with
`source: field-report` or `source: vendor-register` did not go through this
procedure in full; their `notes` field says what was and was not captured.

## Test bench

To be completed with the first `lab-test` record. Required content, in this
order, so that a reader can reproduce the setup:

1. Host equipment: vendor, model, serial (last 4 digits), firmware version at
   time of test. One line per host.
2. Reference peer: genuine OEM transceiver used on the far end, its part
   number and serial.
3. Fibre plant: patch cord type and length, attenuator if used.
4. Instruments: optical power meter model, serial, last calibration date.
5. Photograph of the bench.

## Procedure

1. Record the module part number and serial from the label and from the
   EEPROM (`tools/read_eeprom.py` or host CLI).
2. Insert the module into a production data port, not a management port.
3. Connect to the reference peer over the stated fibre.
4. Bring the port up with default configuration. Do not apply any
   "allow unsupported transceiver" setting unless documented in `notes`.
5. Capture `show interface transceiver detail` (or the vendor equivalent)
   and `show interface counters errors` into `data/tests/<year>/<month>/<id>.txt`.
   The expected layout is shown in
   [examples/show-interface-transceiver-detail.example.txt](examples/show-interface-transceiver-detail.example.txt).
   That file is a hand-written, simulated example of the format. It is not a
   capture from equipment and is not attached to any test record.
6. Read DDM values from the host and compare with the power meter reading at
   the module output. Record both.
7. Leave the link up for 24 h. Capture error counters again.
8. Fill the JSON record. The person who ran the test is `operator`. A second
   person checks the record against the captures and is `verified_by`.

## Result criteria

| result | criteria |
|---|---|
| pass | link up with default configuration, DDM readable, zero errors after 24 h |
| partial | link up, but at least one of: DDM not readable, host warning, non-default configuration required, errors after 24 h. Notes must say which. |
| fail | link does not come up, or the host rejects the module |

## Sampling

Measured batch values in `data/modules/*.json` come from a random sample of
the stated `sample_size` taken from one production batch. Batch id, date,
instrument and operator are recorded with the values.

## Changes to published records

Records are never edited after publication except to fix typos that do not
change any value. A retest produces a new record whose `superseded_by` link
is set on the old one. `fail` records stay.
