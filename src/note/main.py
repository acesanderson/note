import sys
import subprocess
import urllib.parse
import os
from pathlib import Path
import argparse
from rich.console import Console

console = Console()

OBSIDIAN_PATH_STRING = os.getenv("OBSIDIAN_PATH")
OBSIDIAN_PATH = Path(OBSIDIAN_PATH_STRING).expanduser()
print(OBSIDIAN_PATH)


def get_stdin() -> str:
    """
    Get implicit context from clipboard or other sources.
    """
    context = sys.stdin.read() if not sys.stdin.isatty() else ""
    return context


def open_note_in_obsidian(note_path: Path):
    # Open in Obsidian
    relative_path = note_path.relative_to(OBSIDIAN_PATH)
    vault_name = "morphy"
    obsidian_uri = f"obsidian://open?vault={urllib.parse.quote(vault_name)}&file={urllib.parse.quote(str(relative_path.with_suffix('')))}"

    if sys.platform == "darwin":
        subprocess.run(["open", obsidian_uri])
    else:  # Linux/Sway
        subprocess.run(["xdg-open", obsidian_uri], stderr=subprocess.DEVNULL)


def main():
    context = get_stdin()
    parser = argparse.ArgumentParser(description="Save stdin to Obsidian note.")
    parser.add_argument(
        "note",
        type=str,
        help="The name of the Obsidian note to save the stdin content to, sans extension.",
    )
    # Add an "--open"/"-o" boolean flag to open the note after saving
    parser.add_argument(
        "--open",
        "-o",
        action="store_true",
        help="Open the note in Obsidian after saving.",
    )
    args = parser.parse_args()
    if not context:
        print("No stdin input provided.")
        sys.exit(1)
    note_path = OBSIDIAN_PATH / f"{args.note}.md"
    if note_path.exists():
        console.print(f"[red]Note {note_path} already exists. Overwriting.[/red]")
    with open(note_path, "w") as note_file:
        note_file.write(context)
    console.print(f"Saved stdin content to {note_path}", style="bold green")
    if args.open:
        console.print("Opening in Obsidian...", style="bold blue")
        open_note_in_obsidian(note_path)


if __name__ == "__main__":
    main()
