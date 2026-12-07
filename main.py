"""This program writes one line, the agent's excuse, to entry.txt."""

import os
from pathlib import Path

ENTRY_TEXT = "I opened 47 tabs investigating an AWS outage before realizing I pointed production to locahost."

def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target_file = output_dir / "entry.txt"
    target_file.write_text(ENTRY_TEXT, encoding="utf-8")
    os.chmod(target_file, 0o644)
    print(f"Wrote {len(ENTRY_TEXT)} characters.")

if __name__ == "__main__":
    main()
