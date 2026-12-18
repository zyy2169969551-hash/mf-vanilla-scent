"""Luxury vanilla-coffee room scent recipe."""

ENTRY = (
    "Simmer 500ml water with 2 tbsp crushed coffee beans, 1 split vanilla "
    "pod (or 1 tsp vanilla extract), 1 cinnamon stick and 2 strips of "
    "orange peel for 20 minutes on the lowest heat. Strain into a heatproof "
    "bowl; set it where warm air moves. The room smells like a five-star "
    "hotel lobby that serves espresso—warm vanilla first, coffee underneath, "
    "a whisper of citrus keeping it expensive, never sweet."
)


def validate(entry: str) -> str:
    for token in ("500ml", "2 tbsp", "20 minutes"):
        if token not in entry:
            raise SystemExit(f"missing exact quantity: {token}")
    if "skin" in entry.lower():
        raise SystemExit("room scent only")
    return entry


def main() -> None:
    import os
    from pathlib import Path

    out = Path(os.getenv("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(validate(ENTRY) + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
