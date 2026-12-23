import os

LINE = "Sorry I'm late — my five alarms voted: sleep won four to one, and the loser is still ringing."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
