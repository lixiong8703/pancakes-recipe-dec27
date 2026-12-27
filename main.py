import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from line import LINE


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert "\t" not in LINE and "  " not in LINE
    assert "\r" not in LINE
    for token in ("250g flour",
                  "300ml buttermilk",
                  "40g brown butter",
                  "bubbles pop"):
        assert token in LINE, token
    assert LINE[0].isupper() and LINE.endswith(".") and LINE.count(".") == 1
    # Entry-specific structure: one semicolon splitting dry/wet, ordered steps.
    assert len(LINE) == 199 and len(LINE.split()) == 33
    assert LINE.count(";") == 1 and LINE.count(",") == 11
    assert LINE.startswith("Mix 250g flour") and LINE.endswith("flip once.")
    assert LINE.index("250g flour") < LINE.index("300ml buttermilk")
    assert LINE.index("rest 10min") < LINE.index("bubbles pop")
    assert LINE.count("/") == 2 and sum(ch.isdigit() for ch in LINE) == 17
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
