import os
from pathlib import Path

ENTRY = (
    "★★☆☆☆ He empties me without blinking — $140 telescope, still boxed — "
    "but his daughter's crayon drawing, folded in me since 2019, was never "
    "spent or creased. I'm not his wallet; I'm her frame."
)


def output_path() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not raw:
        return Path("/output/entry.txt")
    path = Path(raw)
    if path.suffix == ".txt":
        return path
    return path / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
