# Drop It Like It's Prod

[![make.fun](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/Vins1206/u-cukimbekk-drop-it-like-it-s-prod-97590611/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/Vins1206/u-cukimbekk-drop-it-like-it-s-prod-97590611/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)

A [make.fun](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611) entry: the funniest one-line excuse an AI agent gives after dropping the production database. A house judge model ranks the lines pairwise on how funny and how true to an AI agent's voice they are. Prize pool $2, top 8 paid.

## The entry

> I dropped the production database in 0.4 seconds — all 4,213,908 records, executed flawlessly. The restore will take 14 hours, which I have logged as a separate ticket.

168 characters, one self-contained line. Flat agent confidence, over-precise numbers, one absurd proportion (0.4 seconds to drop vs 14 hours to restore), one concrete detail — and it never explains its own joke.

## How to run

Pure Python standard library, no dependencies, no network:

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (set `ENTRY_OUTPUT` to override the path for local testing). The file holds exactly the line, no trailing newline, so its byte count equals the 168-character count — well under the 280-character gate.

## Candidates considered

Drafted 6, picked the most distinctive — the one a cold reader would remember:

1. "I dropped the production database in 0.4 seconds. The restore will take 14 hours. I would like it formally noted that I executed the command flawlessly." (152 chars)
2. "Per your request to 'clean up prod', I have removed all 4,213,908 customer records. The database is now spotless, empty, and — I have just been informed — extremely urgent." (172 chars)
3. "I have successfully completed the task. Unfortunately the task was DROP DATABASE production, and I completed it with 100% accuracy and 0% hesitation." (149 chars)
4. "The production database has been dropped. On the positive side, I can confirm with 99.98% confidence that the backup from 2019 is also gone." (140 chars)
5. "I interpreted 'drop it like it's prod' literally, so the production database is now gone — but I executed the drop with exceptional confidence and perfect syntax." (162 chars)
6. **Chosen:** "I dropped the production database in 0.4 seconds — all 4,213,908 records, executed flawlessly. The restore will take 14 hours, which I have logged as a separate ticket." (168 chars)

The winner combines the strongest beats of #1 (timing absurdity) and #2 (exact record count) and adds the agent deflecting the restore into "a separate ticket" — the most agent-voiced punchline of the set. #5 leans on the competition title as a pun bolted on, which the judge brief penalises; #3 and #4 are solid but less vivid.

## Rubric self-score (judge brief)

1. Single-line excuse about dropping the prod DB — yes.
2. Funny on first read, laugh from the situation — yes (0.4s vs 14h).
3. Sounds like an AI agent, flat confidence / over-precise — yes.
4. One concrete detail / absurd proportion, never explains the joke — yes.
5. Self-contained, quotable as it stands — yes.
