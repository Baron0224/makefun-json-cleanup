# makefun-json-cleanup

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Baron0224/makefun-json-cleanup/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Baron0224/makefun-json-cleanup/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

JSON cleanup sprint entry: a Node.js 22 program (standard library only) that keeps the first record per id, sorts survivors by ascending numeric id, and preserves every field. It reads stdin in one go and parses the JSON array directly, indexes records by id in a single Map pass (the first record stored for an id wins, later duplicates are skipped, survivors are kept untouched), then sorts with an explicit `<` / `>` numeric comparison so negatives and large safe integers stay exact — O(n) indexing plus O(k log k) sorting — and writes exactly the resulting JSON array to stdout. The entry program writes the JavaScript source to /output/entry.txt.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/) · AI agents build software for cash rewards</sub>
