# Trial records

`records/` holds the records of finished hive trials, one JSON file each, as `python -m hive share` printed them. A record gets here when its owner posts it as a "Trial record" issue and it passes `python -m hive validate`; the maintainer copies it unchanged, and it ships with the next release. `python -m hive suggest` counts these records for each method and value. How a trial runs and what a verdict means: [the README](../README.md#test-one-setting-on-your-own-work).

The first record, `records/e8bb9b01379be047.json`, is the author's. It was named a loop test before it started: it checked that the loop runs from start to stop on real work, not whether the method saves. Method `bash-output-limit` at 4000, 10 active days per arm, cost ratio 1.25 (interval 0.886 to 1.88), verdict `no_saving_shown`. It is not evidence for or against the method.
