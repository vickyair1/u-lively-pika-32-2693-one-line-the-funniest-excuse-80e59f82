import os

ENTRY = "Calling in sick: the pharmacy cashier took one look at me, slid the tissues over like a bartender, and whispered, 'Tell work I said no.'"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
