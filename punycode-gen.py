
import requests
import sys

CONFUSABLES_URL = "https://unicode.org/Public/security/latest/confusables.txt"

def fetch_confusables():
    resp = requests.get(CONFUSABLES_URL, timeout=10)
    resp.raise_for_status()
    return resp.text.splitlines()

def parse_confusables(lines, target_char):
    target_cp = f"{ord(target_char):04X}"
    variants = set()
    for line in lines:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        src_field, tgt_field, _ = [p.strip() for p in line.split(';', 2)]
        src_cps = src_field.split()
        tgt_cps = tgt_field.split()
        # We only care about single codepoint source variants mapping to exactly our char
        if len(src_cps) == 1 and len(tgt_cps) == 1 and tgt_cps[0].upper() == target_cp:
            variants.add(chr(int(src_cps[0], 16)))
    return sorted(variants)

def main():
    try:
        lines = fetch_confusables()
    except Exception as e:
        print(f"Error fetching confusables.txt: {e}")
        sys.exit(1)

    char = input("Enter a single character: ").strip()
    if len(char) != 1:
        print("Please enter exactly one character.")
        sys.exit(1)

    variants = parse_confusables(lines, char)
    if not variants:
        print(f"No single-character homoglyphs found for '{char}'.")
        sys.exit(0)

    print(f"\nFound {len(variants)} homoglyph variants for '{char}':\n")
    for v in variants:
        try:
            puny = v.encode("idna").decode()
        except Exception:
            puny = "(could not encode)"
        print(f"{v}  →  {puny}")

if __name__ == "__main__":
    main()