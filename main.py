"""Write the one-line late-to-work excuse for the make.fun bounty."""

SETUP = "I left early, but my GPS took 'recalculating' personally"
PAYOFF = "and gave my commute a plot twist, a sequel, and a post-credits scene."
LINE = f"{SETUP} {PAYOFF}"

assert len(LINE) <= 160, f"entry is {len(LINE)} characters, over the 160 limit"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
