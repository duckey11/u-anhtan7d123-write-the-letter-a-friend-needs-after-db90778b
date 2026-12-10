# makefun anchor b2f4a6dd9986cbadd1716f356199c43f907ac6d2 round 34700756
"""Write one short, warm letter to a friend after their first crypto mistake."""
import os

LETTER = (
    "Dear Sam,\n"
    "\n"
    "That sinking feeling, I know it. You copied the address, checked it "
    "twice, pressed send, and then you saw it: one letter wrong, and your "
    "first $40 of crypto gone to a place it can never come back from. I "
    "lost $25 the same way two years ago, and I can still see myself "
    "staring at the screen, waiting for it to undo itself. It never "
    "does.\n"
    "\n"
    "Here is the one thing I wish someone had told me that night: never "
    "send it all at once. Send a dollar first, wait until it lands, then "
    "send the rest. One small test turns a disaster into a shrug. The "
    "money is gone, but the lesson is cheap.\n"
    "\n"
    "You are not careless. You are new, and new can be fixed. Go again, "
    "slowly this time.\n"
    "\n"
    "Your friend,\n"
    "Alex"
)

def main():
    os.makedirs("/output", mode=0o755, exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)
    os.chmod("/output/entry.txt", 0o644)

if __name__ == "__main__":
    main()
