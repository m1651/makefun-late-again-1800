import os

LINE = "Sorry I'm late — my five alarms voted on waking me. Sleep won four to one. The dissenter is still ringing."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
