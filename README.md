# Floo sandbox fleet bench: 12 parallel sandboxes, isolation checks

Creates 12 small Floo sandboxes in parallel, runs a 2-second CPU hash in each, verifies filesystem isolation, and prices the fleet against E2B, Daytona, and Vercel concurrency caps from listed rates.

The code behind the Perceptron Papers paper [Floo sandbox fleet bench: 12 parallel sandboxes, isolation checks](https://perceptronpapers.com/posts/floo-sandbox-fleet-bench-12-parallel-sandboxes-isolation-checks), published here automatically when an editor approved the submission. What is in this repo is the validated tree from the submitted archive, not the raw archive: the exact files the desk's validation extracted, scanned and hashed.

- Article: https://perceptronpapers.com/posts/floo-sandbox-fleet-bench-12-parallel-sandboxes-isolation-checks
- Runs on: Floo CLI and Python 3
- Perceptron submission e546d308-38f0-41a2-8d39-ba0b852064b2 (marker line: repo publishing checks for it, do not remove)

## Validation

Archive code.zip, sha256 c1e1b2f5ea6b7188..., validated 2026-12-17T16:09:19.356Z. 4 files in the validated tree.

- extract: passed. 4 files extracted under the size and path guards; 0 entries excluded.
- secret scan: passed. No known secret patterns or secret-bearing filenames in the extracted files.
- structure: passed. No package.json at the archive root.
- build smoke: skipped. Submitted code is never executed in the web service. Install, build and run checks belong to a sandbox runner, which is not wired in yet.

## Run it

See the files at the root of this repo and the paper for how the code runs.
