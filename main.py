import os

LINE = "Solana lets a street vendor in Jakarta take payment from a buyer in Berlin in seconds, for a fraction of a cent — no bank in between."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
