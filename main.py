"""A tiny deterministic forecast for a very guarded calendar."""

from pathlib import Path


class CalendarForecast:
    """Assemble the prediction from its three calendar decisions."""

    year = 2030
    declined_meetings = 9

    def clauses(self):
        opening = f"In {self.year}, my AI calendar will"
        refusals = f"decline {self.declined_meetings} meetings"
        protection = "protect my lunch"
        brave_event = "schedule the week's bravest event: 'actually doing the work.'"
        return opening, refusals, protection, brave_event

    def render(self):
        opening, refusals, protection, brave_event = self.clauses()
        return f"{opening} {refusals}, {protection}, and {brave_event}"


def destination():
    """Return the harness output path, with a local fallback for testing."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback
    return primary


def main():
    line = CalendarForecast().render()
    if not 1 <= len(line) <= 160:
        raise ValueError("prediction must fit within 160 characters")
    if "\n" in line or not line.strip():
        raise ValueError("prediction must be one non-empty line")
    destination().write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
