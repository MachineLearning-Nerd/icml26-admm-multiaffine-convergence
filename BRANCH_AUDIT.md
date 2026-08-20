# Branch and commit audit

## Source state

- Source tip before this standardization:
  87e164fc1b14a861e95e616ccc4d6cf632f8f258.
- The former repository name was
  icml26-repro-MyBVUgacQ9-admm-multiaffine.
- The source history had four reachable commits and no paper-version,
  experiment, or orx branches in scope.
- The original migration already exposed main as the publication branch.
- Recovery bundle SHA-256:
  a40241647aa4b1b537aa962ed2ab51638ac411f921da5fff4c1e74268154ffe9.

The recovery bundle preserves the complete pre-standardization history.

## Current branch policy

- main is the only canonical branch.
- New evidence should use a descriptive audit/... branch and record the paper
  version, command, inputs, outputs, controls, and limitations before merging.
- No master, orx, or orx-* branch is part of the intended published state.

## Attribution policy

All reachable published commits use:

MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>

This identity is repository-maintenance attribution. It does not claim
authorship of the paper or its implementation.
