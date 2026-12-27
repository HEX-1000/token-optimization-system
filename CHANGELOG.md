# Changelog

## 0.27.1 (2026-12-27)

- Prices for Claude Opus 5.6 and Claude Sonnet 5.6: `api-v4`, read from the pricing page on 2026-12-27. The prices of the other models are the same as in `api-v3`. Before, calls to the two models had no price and were left out of every weighted total.
- `sense`, `suggest`, `baseline`, `replay`, `simulate --own` and `trial start` now use the same price file as `report`. Before, they used `api-v1`, which has five models.
- After the update, run `python -m hive sense` once. It prices the sessions again whose logs still exist; a session whose log Claude Code has deleted keeps its old numbers. Finish or stop a running trial before the update; otherwise its record gets the flag `code_changed`.
- The hive package is 0.2.1. Retrieval server: unchanged, still 0.25.2.

## 0.27.0 (2026-12-12)

- The trial loop is documented and released: it switches one Claude Code setting on and off on random days of your own work and judges the cost per typed prompt. See "Test one setting on your own work" in the README.
- The first trial record ships in `results/records/`, the author's loop test of `bash-output-limit` at 4000: verdict `no_saving_shown`. `results/README.md` describes it.
- A trial needs Claude Code 2.1.341 or newer, because earlier versions could undo another program's edit to `settings.json`. `suggest` and `trial start` name both versions when the client is older.
- The trial file holds the SHA-256 of every package file a tick, a stop and a record use. If one is replaced during a trial, the record gets the flag `code_changed`.
- `hive trial status` prints a warning when the last applied tick is more than 48 hours old.
- `hive trial start` and `hive record` print one line when the plan is not set (`hive config --plan`).
- Records: `client` has `version_low` and `version_high`, and all three client versions come only from the trial's own sessions. `hive` is the package version that started the trial.
- `hive suggest` counts a shared record only on the line of its own value and catalog version.
- `hive report`: the shortest period is 7 days; a shorter `--days` ends with one line and exit code 2.
- Model ids are matched to the price file by one rule (see the README). A Bedrock or Vertex id gets the first-party price, and Checks counts those calls. An id that is not in the price file has no price; before, a newer model could take the price of an older line, such as `claude-fable-5` for `claude-fable-5-3`.
- Prices: `api-v3`, read from the pricing page on 2026-12-12, with the same prices as `api-v2`.
- The hive package is 0.2.0. Retrieval server: unchanged, still 0.25.2.

## 0.26.2 (2026-11-28)

- Fix: `scripts\connect-claude-desktop.ps1 -Undo` now removes the one entry `token-optimization-system` from Claude Desktop's config file and leaves the rest as it is. Before, it put back the newest backup of the whole file. After a second run of the script that backup already held the entry, so `-Undo` left it in place, and changes made to the config after the backup were lost.
- The same script no longer replaces a backup that it made in the same second.
- README: the result of a second check of real use. Under an instruction to use it, Claude Code called the retrieval server 3 times in 57 sessions. Work on the retrieval server is paused.
- Retrieval server: unchanged, still 0.25.2. The hive package stays 0.1.0.

## 0.26.1 (2026-11-22)

- `python -m hive report` has a table of thinking by model: thinking tokens written as output, the cost of re-reading them in later calls, and the total of both with its share of all cost. On the author's machine the total is 30.8% of the weighted cost; the output alone is 18.4%.
- New table: the effort levels found in the logs, with calls and thinking tokens per call by model. Logs without an effort field still work.
- Both tables give the most a lower effort level could remove, not a saving.
- Retrieval server: unchanged, still 0.25.2. The hive package stays 0.1.0.

## 0.26.0 (2026-11-22)

- New: `python -m hive report` shows where the tokens of your Claude Code sessions went, by source, model and token kind. It reads Claude Code's session logs and writes nothing.
- New: `python -m hive sense` keeps one row of numbers per session, `baseline` shows how steady your days are, and `replay bash-output-limit` estimates what cutting long command output would have saved. The estimate comes from your logs and no model call backs it.
- The package also holds the code of a loop that tests one Claude Code setting on random days. It is being tested on the author's machine and is not released or documented yet.
- Retrieval server: unchanged, still 0.25.2.

## 0.25.2 (2026-10-26)

First public release.

- Retrieval and selection: V0.25.0, unchanged.
- Output: compact format. On the 89-question evaluation suite it delivers 24,546 tokens where the original V0.25.0 format delivered 55,710.
- Renamed from "Claude Token Optimizer" to "Token Optimization System". Name only: on the 89 questions, all 267 compact, debug and search outputs are identical to the previous build apart from the name in the first line.
- Windows install, index and Claude Desktop connection scripts.
