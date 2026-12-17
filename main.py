import os

ENTRY = """import { readFileSync } from "node:fs";

// First record per id wins; later duplicates are dropped whole.
// Records are stored untouched, so every field is preserved.
// One pass indexes the survivors; only they are sorted.
const inputRecords = JSON.parse(readFileSync(0, "utf8"));
const firstById = new Map();
for (const record of inputRecords) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Compare, never subtract: exact for negative ids and for
// ids at the safe-integer extremes alike.
const records = [...firstById.values()]
  .sort((a, b) => (a.id > b.id) - (a.id < b.id));
process.stdout.write(JSON.stringify(records));
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
