# Candidates considered:
# - Cat archived the text and ordered a scratching post (fun, less plausible).
# - Phone chilled in the fridge beside leftover lasagna (clear, softer turn).
# - Text buried under family-group fence photos (relatable, specific, turn).
# Winner below: number + named uncle + mundane prop + archaeologists digging.
import os

LINE = (
    "Sorry, your text got buried under 47 photos of Uncle Dave's new fence "
    "in the family group chat, and the archaeologists only dug it out this morning."
)


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
