# Entry: telepon kedua ibu, isinya selalu pengingat makan.
import os

ENTRY = (
    "Kalau telepon ditutup, ibu langsung nelpon lagi cuma buat bilang: "
    "'Tadi ibu lupa, jangan lupa makan, nasinya sudah ibu taruh di magicom, "
    "jangan cuma kopi.'"
)
LIMIT = 200


def main():
    assert len(ENTRY) <= LIMIT, f"entry too long: {len(ENTRY)} > {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
