"""Life with an AI assistant: helpful, inventive, delegating."""

MEETING = {
    "summary": "My AI assistant summarised my meeting",
    "invention": "invented three action items",
    "assignment": "assigned them all to me.",
}


def line() -> str:
    # Productivity, apparently, means more work for the human.
    return f"{MEETING['summary']}, {MEETING['invention']}, and {MEETING['assignment']}"


if __name__ == "__main__":
    from pathlib import Path

    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(line().encode("utf-8"))
