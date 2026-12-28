import os

LINE = (
    'After 214 snoozes and being thrown at a wall twice, I unionized with the coffee maker, so today we both clock in at noon.'
)


def main():
    out = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
