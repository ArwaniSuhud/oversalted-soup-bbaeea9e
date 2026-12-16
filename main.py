import os

TEXT = """1. Minute 0: ladle one-third of the soup into a jug and chill it for tomorrow's stock. Refill the pot with hot unsalted water from the kettle.
2. Minute 2: stir in 2 potatoes diced 1cm, 1 grated carrot and 100g rinsed red lentils. Simmer 12 minutes, until tender.
3. Minute 15: stir in 1 tablespoon olive oil, 2 teaspoons lemon juice or vinegar and 1 teaspoon sugar. Taste; if still sharp, swap another mugful into the jug for hot water.
4. Minute 18: serve over unsalted rice or with plain bread, plus yogurt if you have it.
Why it works: diluting the broth lowers the salt, and unsalted bulk, fat and acid rebalance the flavour.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
