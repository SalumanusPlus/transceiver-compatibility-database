# Contributing

## Reporting a compatibility result

Use the issue form "Compatibility report". It asks for host vendor and model,
firmware, module part number and coding, result, and the pasted CLI output.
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

## Translations

`i18n/<lang>.yml` holds labels and title templates. A language page shows an
"original notes in English" banner until `reviewed_by` in that file names the
native technical reviewer and the review date.

## Style

No prices, no availability, no marketing language. Numbers only with a
recorded origin. US English spelling in canonical text. ISO dates.
