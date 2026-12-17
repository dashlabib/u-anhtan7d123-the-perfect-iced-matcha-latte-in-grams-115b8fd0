import os

TEXT = """Perfect Iced Matcha Latte
Whisk 4 g ceremonial matcha with 40 g warm water until smooth and frothy, with no lumps. Stir in 10 g sugar while warm so it fully dissolves. Fill a glass with ice, pour in 180 g cold milk, then slowly pour the matcha over the top for clean layers. Tip: keep a 1:10 matcha-to-water ratio when whisking; a thicker paste makes a richer, less bitter latte. Stir before drinking.
"""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
