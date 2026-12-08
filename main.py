import os

PRICE_CALL = "SOL wicks to $56.37 in 24h"
REASON = "the $60 reclaim fails, BTC drag thins bids, and long liquidations cascade through $58 stops before buyers step in"
LINE = f"{PRICE_CALL}: {REASON}."

def write_entry():
    """Write the prediction line to /output/entry.txt, falling back to ./entry.txt."""
    for directory in ("/output", "."):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return
        except OSError:
            continue


def main():
    write_entry()
    print(LINE)

if __name__ == "__main__":
    main()
