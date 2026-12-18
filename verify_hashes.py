"""Checks every snapshot file against the SHA-256 printed in its run's output file.
Run from this folder:  python verify_hashes.py"""
import hashlib, os, re
total = bad = 0
for run, out in (("run1", "output_confidential.txt"), ("run2", "output_confidential2.txt"), ("run3", "output_enygma3.txt")):
    text = open(os.path.join(run, out), encoding="utf-8").read()
    ok = n = 0
    for h, p in re.findall(r"([0-9a-f]{64})\s+(snapshot\S+)", text):
        n += 1
        try: same = hashlib.sha256(open(os.path.join(run, p), "rb").read()).hexdigest() == h
        except FileNotFoundError: same = False
        ok += same
        if not same: print("   MISMATCH or missing:", run, p)
    print(f"{run}: {ok} of {n} files match")
    total += n; bad += n - ok
print("ALL MATCH" if bad == 0 else f"{bad} problem(s) of {total}")
