"""Write the fixed Donut Duel recipe to the grader's output directory."""

import os


def main() -> None:
    recipe_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "recipe.txt"
    )
    with open(recipe_path, "rb") as recipe_file:
        recipe_bytes = recipe_file.read()
    character_count = len(recipe_bytes.decode("utf-8"))

    output_directory = os.environ["MAKEFUN_OUTPUT_DIR"]
    # New directories must be traversable by the grader's artifact reader.
    os.umask(0o022)
    os.makedirs(output_directory, exist_ok=True)
    entry_path = os.path.join(output_directory, "entry.txt")
    with open(entry_path, "wb") as entry_file:
        entry_file.write(recipe_bytes)
    os.chmod(entry_path, 0o644)

    print(
        f"Wrote {character_count} characters, "
        f"{len(recipe_bytes)} bytes to {entry_path}"
    )


if __name__ == "__main__":
    main()
