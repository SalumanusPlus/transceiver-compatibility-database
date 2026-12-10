# Contributing

## Reporting a compatibility result

Use the [Compatibility report form](https://github.com/SalumanusPlus/transceiver-compatibility-database/issues/new?template=compatibility-report.yml).
It asks for the exact module and coding, host model and firmware, the outcome,
and CLI output with identifying details redacted.
Reports are added to `data/tests/` with `source: community` and your GitHub
handle in `operator`. They are not merged into our own measurements.

## Adding records as a maintainer

1. One test = one JSON file in `data/tests/<year>/<month>/`. Id format
   `T-YYYY-MM-DD-NNNN`. Raw CLI capture next to it as `.txt`, referenced in
   `cli_output`.
2. New host = one file in `data/platforms/`. New module = one file in
   `data/modules/` plus its `data/compatibility/` register.
3. Run `python tools/validate.py` and `python tools/build_docs.py`. Commit
   the regenerated `docs/` together with the data. CI fails otherwise.
4. Commit as yourself. Automated commits must carry
   `Co-authored-by: Name <email>` of the engineer who ran the test.
5. Never edit a published record's values. Add a new record and set
   `superseded_by` on the old one.

## Weekly evidence review

1. **Pick one switch family.** Run `python tools/switch_view.py --list` and
   `python tools/switch_view.py <vendor> --model <model>`. Check GitHub issues
   for new reports and run `python tools/switch_view.py --pending` for test
   records waiting for a named reviewer. Prioritize a specific gap with a
   switch and module that the lab can access.
2. **Log findings in a GitHub issue.** Record the source URL, document revision
   and retrieval date, exact module and OEM part numbers, switch model,
   firmware or minimum supported release if the OEM gives one, and what the
   source actually establishes. Capture incomplete or conflicting findings
   in the issue so the lab can resolve them. Use public source links or
   publishable excerpts. Remove customer identifiers and credentials from
   evidence before posting it.
3. **Record each kind of evidence.** Use the manufacturer datasheet for optical
   parameters and the coding register for vendor-declared coding status.
   Match every product-page link against the full part number, including the
   hardware variant and the side of a BiDi pair. Use the switch OEM's matrix
   to select a reference part and a candidate firmware version. Use Wikipedia
   for terminology and to locate primary sources. A report of an observed
   result belongs in `data/tests/` with the appropriate provenance. Follow
   [the lab methodology](METHODOLOGY.md) for a `lab-test`.
4. **Review and merge.** Add only evidence-supported changes to a pull
   request. Include source links, record all observed outcomes, and regenerate
   docs. Ask the reviewer to check the underlying evidence and add
   `verified_by` when they can verify the result. Add a changelog entry and
   run `python tools/validate.py` and `python tools/build_docs.py --check`
   before merging. Before a release, update the README snapshot and citation
   metadata from the release contents.

Once a month, review open evidence gaps and stale source links in the issues
and choose the next group of switch families to cover.

### First lab candidate

Start with `Q28SSLOLQE010CGP` coded as `QSFP-100G-LR4-S` on a
`C9500-48Y4C`. The current coding register has the Cisco coding, and the
C9500 view shows no test for this module. Confirm the actual lab firmware and
port and capture the outcome using the lab procedure. The Cisco matrix is
the reference for the OEM optic.
[Dataset module](docs/modules/Q28SSLOLQE010CGP.md) ·
[Cisco Catalyst 9500 data sheet](https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-9500-series-switches/nb-06-cat9500-ser-data-sheet-cte-en.html) ·
[Cisco optics-to-device matrix](https://tmgmatrix.cisco.com/?dr=7&npid=50)

## Translations

`i18n/<lang>.yml` holds labels and title templates. A language page shows an
"original notes in English" banner until `reviewed_by` in that file names the
native technical reviewer and the review date.

## Style

No prices, no availability, no marketing language. Numbers only with a
recorded origin. US English spelling in canonical text. ISO dates.
