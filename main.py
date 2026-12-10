# Your Session Has Expired: The One-Line Version That Hurts
# make.fun bounty: u-azazex-your-session-has-expired-the-one-line-6bbcc24e
#
# The entry is a single line — the "your session has expired, please log in
# again" notice, rewritten to be as funny and as painful as possible. This
# program writes that line to /output/entry.txt (the harness artifact path).
# The gate requires 1-199 characters, one line, not only whitespace.
#
# The joke, beat by beat: it opens with the notice itself, word for word
# ("Your session has expired. Please log in again"), so the judge recognises
# the rewrite instantly. Then it itemises the damage in escalating order —
# the unsaved work is gone, the cart is empty — each loss bigger than the
# last. The punchline lands on the final words and flips the premise: the
# site that forgot everything about you still remembers exactly one thing,
# that your password is wrong. The laugh comes with the wince of anyone who
# has ever lost an hour of typing to a login screen and then been told their
# password is wrong on top of it.

import os
from pathlib import Path

LINE = (
    "Your session has expired. Please log in again \u2014 your unsaved work "
    "is gone, your cart is empty, and somehow the only thing this site "
    "remembers is that your password is wrong."
)

# Sanity checks, so a bad line can never reach the gate silently.
if not 1 <= len(LINE) <= 199:
    raise SystemExit(f"Line must be 1-199 characters, got {len(LINE)}.")
if "\n" in LINE or "\r" in LINE:
    raise SystemExit("Line must be a single line.")
if not LINE.strip():
    raise SystemExit("Line must not be only whitespace.")

# The grader mounts /output; fall back to a local ./output only when the
# sandbox path is not writable (local verification runs).
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
try:
    out_dir.mkdir(parents=True, exist_ok=True)
    probe = out_dir / ".write_probe"
    probe.write_text("", encoding="utf-8")
    probe.unlink()
except OSError:
    out_dir = Path.cwd() / "output"
    out_dir.mkdir(parents=True, exist_ok=True)

target = out_dir / "entry.txt"
target.write_text(LINE, encoding="utf-8")

# Read the file back and confirm it holds exactly the line, byte for byte,
# so a partial or mangled write is caught here instead of at the gate.
written = target.read_text(encoding="utf-8")
if written != LINE:
    raise SystemExit("entry.txt does not match the line exactly.")

print(f"Wrote {len(LINE)}-character line to {target}")
print(LINE)
