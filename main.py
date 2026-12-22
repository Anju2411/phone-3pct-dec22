"""Your Phone at 3%: A One-Line Comedy Contest.

Brief: one original funny English sentence, <=140 chars, spoken by
a phone whose battery just hit 3% and is about to die; must land
on first read -- funny, fresh, instantly clear. Humor rule from
PLAYBOOK: one punch, <=60% of gate, specific detail, sting last.
"""

import os

TITLE = "Tell my charger she was the one"
GATE = 140

CANDIDATES = [
    # Winner: dying-wishes list in the phone's own voice; each item
    # is a real phone artifact (unsent apology, screenshots) and the
    # last clause lands the emotional sting on the charger.
    "3% left: send the apology, delete my screenshots, tell my charger she was the one.",
    # Runner-up: privacy flip is clean but a nearer premise.
    "At 3% I finally get privacy. No one can reach me, and the battery takes the blame.",
    # Third: specific and warm, but three saves read slower.
    "Save Grandma's photo, let the group chat die, tell Maps I forgive the rerouting.",
]

LINE = CANDIDATES[0]


def check(line):
    stale = ("low battery mode", "tell my wife", "see you on the other side", "goodbye cruel")
    assert not any(w in line.lower() for w in stale)
    assert len(set(CANDIDATES)) == 3
    assert all(1 <= len(c) <= GATE for c in CANDIDATES)
    assert "\n" not in line and line.strip() == line
    assert "  " not in line
    assert len(line) <= int(GATE * 0.6), "humor: under 60% of gate"
    assert 25 <= len(TITLE) <= 45


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{TITLE} | {len(LINE)}/{GATE}: {LINE}")


if __name__ == "__main__":
    main()
