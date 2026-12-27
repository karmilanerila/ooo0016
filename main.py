import os

ENTRY = (
    "You poked elevator buttons with me, propped the laundry door, "
    "and dueled a pigeon at the bus stop, so the storm only signed my paperwork."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
