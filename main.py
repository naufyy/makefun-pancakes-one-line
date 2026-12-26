import os

ENTRY = (
    "Mix 120g flour, 2 tsp baking powder, 1/2 tsp soda and salt with "
    "170ml buttermilk and 1 yolk, rest 10 min, fold in 1 white beaten "
    "with 1 tbsp sugar, fry medium-low until bubbles stay open, flip once."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
