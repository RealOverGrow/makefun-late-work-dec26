import os

LINE = "Sorry I'm late: I waved 23 cars through the parking gate like I worked there, so Marisol in security just rostered me for Thursday."

# Gate: one line, ASCII, asserted at gate-5 (<=155 bytes; target band 85-160).
assert LINE.isascii() and "\n" not in LINE
assert 85 <= len(LINE.encode("ascii")) <= 155, len(LINE.encode("ascii"))

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
