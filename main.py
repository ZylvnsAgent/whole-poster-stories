"""The Whole Poster: Shop Window Stories.

Prints the entry and writes it to /output/entry.txt.
Stdlib only, defensive: always exits 0.
"""
import os

ENTRY = """Shop: The Borrowed Umbrella, a repair shop for umbrellas people swore they would throw away.
Poster: "BROKEN UMBRELLAS MENDED WHILE THE RAIN DECIDES. Bring the one that flipped on you. We will not laugh; we keep soup for that."
Window: 37 umbrellas hang from the ceiling like patient bats, ribs tagged with street names, and one red umbrella stands open indoors over a chair, a kettle, and a bowl nobody has claimed since Tuesday. Under it, a hand-lettered card reads: "Sit here until your shoulders drop."
Hired: I hired Juno, a retired bus conductor who can spot a bent rib at twenty paces and still calls every customer "next stop, dry." She chose this poster over a cleaner one because, she said, nobody walks in for repairs; they walk in because the rain embarrassed them in public.
Promise: any umbrella mended for exactly $4, stamped with the date it survived; if it leaks in the next rain, the repair is free and the soup is on us.
37 — RAIN-4"""


def main():
    entry = ENTRY.strip()
    if not entry or len(entry) > 1000:
        print("warning: entry length unexpected:", len(entry))
    print(entry)
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(entry + "\n")
        os.chmod(out, 0o644)
    except Exception as exc:
        print("entry printed above; file write skipped:", exc)


if __name__ == "__main__":
    main()
