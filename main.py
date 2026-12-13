from pathlib import Path

ONE_LINER = (
    "My AI coworker has memorized every company document except "
    "'Please Stop Replying All.'"
)


def main() -> None:
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(ONE_LINER, encoding="utf-8")


if __name__ == "__main__":
    main()
