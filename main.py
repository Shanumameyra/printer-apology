"""The Printer Apology — make.fun one-liner entry.

Writes one original apology line from an office printer to /output/entry.txt.
The grader mounts the repo read-only, so no local file write is attempted
without a guard: any optional local copy is wrapped in try/except OSError.
"""
import os

LINE = (
    "Sorry I jammed. You fed me paper cheaper than the office coffee, "
    "then blamed the only employee who can't quit."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, must be 1-120"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Optional local copy for humans running this outside the grader.
    # The grader mounts the repo read-only, so this must never crash the run.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
