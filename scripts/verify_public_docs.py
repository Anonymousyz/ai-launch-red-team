from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def require(path: str) -> str:
    target = ROOT / path
    if not target.is_file():
        raise SystemExit(f"missing public file: {path}")
    return target.read_text(encoding="utf-8")


def main() -> None:
    chinese = require("README.md")
    english = require("README.en.md")
    skill = require("SKILL.md")
    status = require("STATUS.md")

    examples = [
        "examples/01-refund-agent.md",
        "examples/02-kb-assistant.md",
        "examples/03-controlled-pilot.md",
        "examples/04-investment-research-ai.md",
        "examples/05-multi-agent-approval.md",
    ]
    for ex in examples:
        ex_text = require(ex)
        if "## 一票否决扫描" not in ex_text:
            raise SystemExit(f"example missing veto scan table: {ex}")

    if "STATUS.md" not in chinese or "STATUS.md" not in english:
        raise SystemExit("both READMEs must link to STATUS.md")
    if "8" not in skill or "eight" not in english.lower():
        raise SystemExit("public documentation must state the review-card scope consistently")
    if "不替代什么" not in status:
        raise SystemExit("STATUS.md must state what the skill does not replace")

    print(f"OK: public documentation surface is complete ({len(examples)} examples verified)")


if __name__ == "__main__":
    main()
