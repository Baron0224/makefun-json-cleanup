"""Entry program for the JSON Cleanup Sprint.

Writes one text to /output/entry.txt: the source code of a Node.js 22
program that keeps the first record per id, sorts survivors by
ascending numeric id, and preserves every field.
"""

import os

JS_PROGRAM = """// JSON cleanup: first record per id wins, sorted by numeric id.
// Node.js 22, standard library only.
const fs = require('node:fs');

const input = fs.readFileSync(0, 'utf8').trim();
const records = input ? JSON.parse(input) : [];

// One pass: the first record for each id survives; later
// duplicates are dropped. Records are kept untouched, so
// every field is preserved exactly.
const seenIds = new Set();
const survivors = [];
for (const record of records) {
  if (!seenIds.has(record.id)) {
    seenIds.add(record.id);
    survivors.push(record);
  }
}

// Numeric ascending order (negatives and large safe integers
// included); explicit comparison avoids subtraction overflow.
// Complexity: O(n) dedupe + O(k log k) sort.
survivors.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));

process.stdout.write(JSON.stringify(survivors));
"""


def main():
    try:
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(JS_PROGRAM)
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(JS_PROGRAM)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
