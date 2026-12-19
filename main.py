"""Entry program for the JSON Cleanup Sprint.

Writes one text to /output/entry.txt: the source code of a Node.js 22
program that keeps the first record per id, sorts survivors by
ascending numeric id, and preserves every field.
"""

import os

JS_PROGRAM = """// JSON cleanup: first record per id wins, sorted by numeric id.
// Node.js 22, standard library only.
const fs = require('node:fs');

// Read stdin in one go; the input is always one valid JSON
// array of records (an empty array is allowed).
const records = JSON.parse(fs.readFileSync(0, 'utf8'));

// Index by id in a single pass. The first record stored for an
// id wins, so later duplicates are skipped; survivors are kept
// untouched, preserving every field.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Sort survivors by ascending numeric id. Comparing with < and >
// (not subtraction) keeps negatives and large safe integers
// exact. O(n) indexing plus O(k log k) sorting.
const survivors = [...firstById.values()];
survivors.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));

// Write exactly the resulting JSON array.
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
