import os

# Your Fridge Light Saw Everything at 3 A.M.: one line spoken by the
# fridge light at 3 a.m. It names the leftover concretely (cold pizza),
# gives the excuse mumbled mid-bite, names who gets blamed at breakfast
# (the dog, in the task's own wording), and turns on its last clause:
# the light never blinks.
LINE = "Third night this week: cold pizza at 3 a.m., 'just checking if it's still good,' and the dog gets blamed at breakfast. I never blink."

def main():
    # The gate requires 1 to 160 characters, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line must be 1-160 chars, got {len(text)}"
    out_path = "/output/entry.txt"
    # For local testing, fall back to ./output/entry.txt if /output is not writable
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)

if __name__ == "__main__":
    main()
