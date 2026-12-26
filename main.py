"""Life in 2026 review — one-line entry."""

# The free trial ended in March; the bills did not.
ENTRY = "One star: my free trial expired in March, and customer support says the full version of my life costs extra."


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
