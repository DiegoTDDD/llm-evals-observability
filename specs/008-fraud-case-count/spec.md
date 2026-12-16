# The live fraud headline says how many cases it is on

## Problem

fraud-investigation-agents now evaluates on 150 cases and reports the graph tied with the rules
(79% each). The weekly live run here pins the run-3 version on the original 30 cases, where the
graph reads 83% against 80%. Without the case count the two read as contradicting each other.

## Tasks

- [x] T1 `readme_live.py` reads the case count from the project's results.json and writes
      "on N cases" into the fraud headline; unit test.
- [x] T2 The README's current live block shows "on 30 cases".
