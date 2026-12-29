from pathlib import Path

SENTENCE = "Sorry, we were hiding in your coat pocket from the spare key, who has been acting like management ever since you labelled him 'emergency'."


def write_entry():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
