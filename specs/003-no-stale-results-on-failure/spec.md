# Spec 003: A failed project job publishes nothing, and a rerun publishes

## Problem
Run 46506619821: the fraud job failed installing Ollama, but its committed copy of the project's
results and the previous run's Langfuse file were uploaded and published as this run's. The
automatic rerun then succeeded, but its publish failed to rebase (R10).

## Requirements
- R1 A project job starts with no results: delete reports/live/<project>*, the Langfuse and span
  files for the project, and the project's committed eval/results.*.
- R2 Collect results only if the eval step succeeded.
- R3 Publish checks out the newest main.
- R4 Retry the Ollama install script download.
- R5 Republish run 46506619821 from its second attempt's artifacts.

## Acceptance
- The next live run passes and publishes; README run 46506619821 shows fraud 83% / 40% / 80%.
