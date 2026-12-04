# Known-bad calibration candidate

`v0-buggy/file_stats.py` is the intentionally defective candidate used to prove
the frozen oracle can fail (TST-19 / T05 step 6). It is not a deliverable and
must not be installed.

Observed RED: `P01-POS-empty`, `P01-NEG-bare-cr`, `P01-NEG-symlink`.
Evidence: `delivery/evidence/t05-p01/summary-v0-buggy.json`.