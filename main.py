"""Entry for make.fun bounty "Last Words at 1 Percent".
Entry text (revised v2): Tell my owner I died doing what I loved: silently judging his screen time while pretending this was a full charge.
Limit: Under 200 characters. No trailing newline is written.
"""
import os
ENTRY = "Tell my owner I died doing what I loved: silently judging his screen time while pretending this was a full charge."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
