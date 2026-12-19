#!/usr/bin/env bash
# Build Rattle's proof checker at a fixed version, then recheck every proof and answer.
set -euo pipefail
cd "$(dirname "$0")"
commit=3237c1496bb7566637d2bacf51c67d8c984d4e56
antt=.rattle/antt/target/release/antt

if [ ! -e .rattle ]; then
  git init -q .rattle
  git -C .rattle fetch -q --depth 1 https://github.com/anthropics/rattle.git "$commit"
  git -C .rattle checkout -q FETCH_HEAD
fi
if [ ! -x "$antt" ]; then
  # Lighter build settings than Rattle's own, so that it fits in 8 GB of memory.
  (
    cd .rattle/antt
    export CARGO_PROFILE_RELEASE_LTO=false
    export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
    export CARGO_PROFILE_RELEASE_OPT_LEVEL=2
    cargo build --release -p antt -j2
  )
fi
python3 tools/generate.py
(cd proofs && "../$antt" check --no-cache src)
