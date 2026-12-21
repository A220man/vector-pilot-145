# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

swipe-bare-filename

## Roadmap

### beats-concrete-numbers — Beats should count spoken numbers as concrete

Status: done

Acceptance:
- spoken numbers like 'five hours' are counted as concrete beats
- PROPER regex uses lookbehind to avoid counting capitalized start-of-sentence words as proper names
- swipe --out works with bare filenames without crashing

Implementation: `skills/ig_reel/beats.py`, `scripts/swipe.py`

Tests: `tests/test_beats_concrete.py`, `tests/test_swipe_bare.py`

### swipe-bare-filename — swipe.py --out crash on bare filename

Status: done

Acceptance:
- python3 skills/ig_reel/swipe.py captured.tsv --out swipe.md works with any filename
- no FileNotFoundError on os.makedirs(os.path.dirname(path))

Implementation: `scripts/swipe.py`

Tests: `tests/test_swipe_bare.py`

