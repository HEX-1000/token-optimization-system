# Measurements on the author's account

This page gives the numbers measured on one account, the author's, with Claude Code on one Windows PC from September to November 2026. The account has been on the Max 5x plan since November 2026. The numbers show where the tokens of that account's sessions went. They are not a saving: no setting was changed to get them, and none of them says that a change would lower your usage. Other work, models and settings give other numbers; `python -m hive report` shows yours.

Dollar figures are API-price equivalents: each token times the API price of its type (uncached input, cache write, cache read, output) for the model that handled the call. They are not a bill. Only Claude Code sessions are counted, because chats in claude.ai and Claude Desktop are not in Claude Code's logs. The tokens are counted by the same code that `python -m hive report` runs, so the categories are the report's. Thinking token counts are exact; the sizes of the prefix, of images and of items that enter the context in the same step are estimates from their characters. An interval written [lo, hi] runs from the 5th to the 95th percentile of a bootstrap.

## Where the cost went, November 7 to 20, 2026

The period has 220 session files (212 main, 8 subagent) whose first record is dated 2026-11-07 to 2026-11-20, 10,188 counted calls from Claude Code 2.1.319 to 2.1.329, and a weighted cost of $999.67. Six calls of a model that has no price in the price file used here (0.1% of the calls) are left out of the dollar figures.

| Compartment | What it holds | Share of weighted cost |
|---|---|---|
| Agentic work | tool inputs and tool results | 47.3% |
| Model and effort choice | thinking, and the cache rebuild after a model switch | 32.1% |
| Chat text | prompts, Claude's text, text that Claude Code injects, compaction summaries | 12.3% |
| Prefix | tool definitions and system text sent with every call | 5.3% |
| Cache rebuild, other causes | the context written to the cache again for another reason, such as a pause longer than the cache lifetime | 1.7% |
| Vision input | images | 1.4% |

Results of Bash and PowerShell commands alone are 15.3% of the weighted cost (7,501 results, $152.53).

By model, Opus 5.5 is 48.1% of the weighted cost, Fable 5.2 44.8% and Sonnet 5.5 7.1%. Fable 5.2 made 2,046 of the 10,188 calls (20.1%).

By kind of token: cache writes 35.0% (writes with a 1-hour lifetime 33.5%), output 34.2%, cache reads 30.8%.

## How plan usage relates to API prices

Claude Code reports how much of the plan's five-hour limit is used, in whole percentage points ("the bar" below). From 2026-11-12 a status line script logged that value each time the status line was updated. The data for the fit is 32 five-hour windows that reset between 2026-11-12 and 2026-11-21, split into 131 intervals; an interval closes once the bar has risen 5 points. The bar rose 697 points in them, and they hold 7,884 calls.

Each interval's rise was fitted, with no intercept, against the API-priced cost of its calls: one rate per model (bar points per API dollar of Fable 5.2, Opus 5.5 and Sonnet 5.5) and two factors, shared by the models, for how the plan counts cache writes and cache reads against output. The fit leaves an error of 1.313 points per interval (root mean square); one rate for all models leaves 2.131. The intervals below come from a bootstrap over the 32 windows with 1,000 draws.

| Quantity | Fitted | Interval | Result |
|---|---|---|---|
| Fable 5.2 rate divided by Opus 5.5 rate | 2.445 | [2.175, 2.774] | differs from 1 |
| Sonnet 5.5 rate divided by Opus 5.5 rate | 2.71 | [1.996, 3.577] | differs from 1 |
| Cache writes against output | 0.7447 | [0.4156, 1.235] | not identified |
| Cache reads against output | 1.538 | [0.9625, 2.694] | not identified |

One API dollar of Fable 5.2 used 2.445 times as much of the five-hour limit as one API dollar of Opus 5.5, and one API dollar of Sonnet 5.5 used 2.71 times as much. At API prices both ratios would be 1. The two factors for cache writes and reads are not identified: the upper end of each interval is about three times the lower end. They are taken as 1, as the API prices them.

Under these weights, with one API dollar of Opus 5.5 as the unit, the shares of the period of November 7 to 20 change:

| | At API prices | Under the first fit's weights |
|---|---|---|
| Fable 5.2 | 44.8% | 61.9% |
| Opus 5.5 | 48.1% | 27.2% |
| Sonnet 5.5 | 7.1% | 10.9% |
| Output | 34.2% | 36.1% |
| Cache writes | 35.0% | 36.9% |
| Cache reads | 30.8% | 27.0% |

Use that Claude Code's logs do not hold also moves the bar: chats in claude.ai and Claude Desktop, another computer, cloud sessions and Claude Code's own calls to Haiku. Where the bar rose while no logged call ran, the rise was taken off (9 of the 697 points); where a logged call ran at the same time, the two cannot be separated. A refit without the 13 intervals with the largest positive error gives 2.337 and 2.041 for the two ratios, both inside their intervals. The ratios describe one account on Max 5x in November 2026. Other plans were not measured, and the way a plan counts usage can change.

The same fit was run again on 2026-12-07, on the 65 windows that reset from 2026-11-21 to 2026-12-07 (483 intervals) and on all 97 windows (614 intervals). It left an error of 2.562 and of 2.359 points per interval. The limit written before the first fit was 2.0, so no ratio is read from the later windows, and the ratios above describe the windows of November 12 to 21 only.

## Thinking stays in the context

A thinking block is billed as output by the call that produces it. It also stays in the context: the next call writes it to the cache, and each call after that reads it, until the next compaction. The logs show this. Over the sessions dated 2026-10-25 to 2026-11-22 (383 main, 22 subagent, 15,489 calls), the growth of the context from one call to the next was fitted against the previous call's thinking tokens and the characters of the new items. The coefficient on thinking is 0.997 for Opus 5.5 (9,356 steps), 0.998 for Fable 5.2 (2,261 steps) and 1.006 for Sonnet 5.5 (2,864 steps), so a thinking block enters the next call's context at its logged size. Of 14,992 normal steps, 2 show the context losing more than 1,000 tokens, both at a thinking drop that Claude Code logged. The API documentation on [extended thinking](https://platform.claude.com/docs/en/build-with-claude/thinking) says that on these models earlier thinking blocks stay in the context and are billed as input.

For November 7 to 20 (the same 10,188 calls, priced with a newer price file that also prices the six calls left out above, total $1,001.44):

| Model | Thinking as output | With its later cache writes and reads | Share of the model's API cost | Share of plan usage (first fit's weights) |
|---|---|---|---|---|
| Fable 5.2 | $110.54 | $168.56 | 37.7% | 23.3% |
| Opus 5.5 | $79.02 | $140.80 | 29.3% | 8.0% |
| Sonnet 5.5 | $7.35 | $12.53 | 17.6% | 1.9% |
| All | $197.00 | $322.31 | 32.2% | 33.2% |

Counted as output alone, thinking is 19.7% of the API cost; with the later cache writes and reads of the same blocks it is 32.2%. The totals include $3.53, an estimate, for thinking inside contexts that were written to the cache again. With the two unidentified factors at the ends of their intervals, the share of plan usage is 27.2% to 36.4% instead of 33.2%. This is not what a lower effort level would save: a lower level can also change the answers and the number of prompts and calls, which these logs cannot show.

## An earlier period, September 10 to November 6, 2026

The period has 125 sessions (124 main, 1 subagent) from 2026-09-10 to 2026-11-06 and a weighted cost of $638.65. Most of it is before the Max 5x plan; the shares use API prices, not the plan. The two periods are different work, so a difference between them is not the effect of one change.

| Compartment | Share of weighted cost |
|---|---|
| Agentic work | 47.0% |
| Model and effort choice | 21.3% |
| Chat text | 12.8% |
| Cache rebuild, other causes | 11.9% |
| Prefix | 4.1% |
| Vision input | 3.7% |
| Residual (tokens no source accounts for) | -0.9% |

Inside agentic work, as shares of the weighted cost of main sessions: results of Bash and PowerShell commands 22.3%, Bash and PowerShell inputs 8.5%, Edit and Write inputs 7.7%, Read results 3.8%, all other tool inputs and results 4.5%.

Two projects carry 96.5% of this period's weighted cost, so the shares describe mostly their work. Cache rebuilds after a pause longer than the cache lifetime cost $49.24 (7.8% of the weighted cost of main sessions) in 12 calls in 7 sessions. The six largest came after pauses of 1.7 to 47 hours, and each wrote 584,000 to 838,000 tokens of context to the cache again.
