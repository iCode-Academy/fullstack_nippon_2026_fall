"""Check ordered PostgreSQL result evidence for the Week 12 DVD Rental PR."""
import json

LEVELS = tuple(f"level-{number}" for number in range(1, 6))
FILES = (*(f"{level}.sql" for level in LEVELS), "results.json")

EXPECTED = {
    "level-1": [[1,"Academy Dinosaur"],[2,"Ace Goldfinger"],[3,"Adaptation Holes"]],
    "level-2": [["Academy Dinosaur",86],["Adaptation Holes",50]],
    "level-3": [[1,8],[1,6]],
    "level-4": [[11496,155],[11541,335],[11563,83]],
    "level-5": [["Action",64],["Comedy",58],["Drama",62]],
}


def validate(files):
    for level in LEVELS:
        filename = f"{level}.sql"
        if not files[filename].strip():
            raise ValueError(f"{filename}: add your SQL solution")

    try:
        actual = json.loads(files["results.json"])
    except ValueError as error:
        raise ValueError(f"results.json: invalid JSON ({error})") from error
    if not isinstance(actual, dict) or actual.keys() != EXPECTED.keys():
        raise ValueError("results.json: include exactly level-1 through level-5")

    for level, expected_rows in EXPECTED.items():
        # JSON equality keeps booleans and numbers distinct and preserves row order.
        if json.dumps(actual[level]) != json.dumps(expected_rows):
            raise ValueError(f"results.json: {level} differs from the expected rows")
    print("W12DVD: five SQL files and ordered results verified. SQL review is required.")
