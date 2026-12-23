import os

TEXT = "Toast soft bun; sear thin 45g beef patty 90s, flip, salt, American cheese, splash water, lid 15s; 2 pickle chips, diced onion, ketchup, mustard; wrap 30s meld."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    with open(path, "r", encoding="utf-8") as f:
        read_back = f.read()
    assert read_back == TEXT, "entry.txt read-back mismatch"
    assert 1 <= len(read_back) <= 160, f"entry length out of range: {len(read_back)}"
    print(f"{path} {len(read_back)} chars")


if __name__ == "__main__":
    main()
