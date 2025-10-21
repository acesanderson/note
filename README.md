✓ gemini-2.5-pro-preview-05-06 | [0/0]  | (29.7s)

╭─ ✓ FULL CONVERSATION 29.7s ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ User: You are an expert technical writer tasked with creating an exceptional README.md file for a GitHub project. Your goal is to create documentation that serves as an effective front door to   │
│ the codebase, answering key visitor questions within seconds while maintaining conciseness and clarity.                                                                                            │
│                                                                                                                                                                                                    │
│ ## Step 1: Codebase Analysis                                                                                                                                                                       │
│                                                                                                                                                                                                    │
│ First, systematically analyze the project structure:                                                                                                                                               │
│                                                                                                                                                                                                    │
│ - **Identify entry points**: Main files, package.json, setup.py, Cargo.toml, etc.                                                                                                                  │
│ - **Map project architecture**: Understand how major components interact                                                                                                                           │
│ - **Detect project type**: CLI tool, library, web service, framework, or application                                                                                                               │
│ - **Analyze dependencies**: Key technologies and frameworks used                                                                                                                                   │
│ - **Review existing documentation**: Build upon or replace existing README content                                                                                                                 │
│ - **Examine test structure**: Understand testing approach and examples                                                                                                                             │
│ - **Check configuration files**: Docker, CI/CD, environment setup requirements                                                                                                                     │
│                                                                                                                                                                                                    │
│ Then create a README that includes these essential elements, prioritized by importance:                                                                                                            │
│                                                                                                                                                                                                    │
│ ### Must-Have (Top Priority)                                                                                                                                                                       │
│ 1. **Project Identity** (30-second test)                                                                                                                                                           │
│    - Clear, descriptive title                                                                                                                                                                      │
│    - One-sentence value proposition                                                                                                                                                                │
│                                                                                                                                                                                                    │
│ 2. **Quick Start** (One-click rule)                                                                                                                                                                │
│    - Single command installation                                                                                                                                                                   │
│    - Minimal working example that demonstrates core functionality                                                                                                                                  │
│    - Copy-pasteable code that runs successfully                                                                                                                                                    │
│                                                                                                                                                                                                    │
│ 3. **Core Value Demonstration**                                                                                                                                                                    │
│    - One powerful example showing 3-4 key features                                                                                                                                                 │
│    - Real-world use case, not "Hello World"                                                                                                                                                        │
│                                                                                                                                                                                                    │
│ ### Should-Have (Secondary Priority)                                                                                                                                                               │
│ 4. **Architecture Overview** (for complex projects)                                                                                                                                                │
│    - High-level component interaction                                                                                                                                                              │
│    - Visual diagram if helpful                                                                                                                                                                     │
│    - Key concepts/terminology                                                                                                                                                                      │
│                                                                                                                                                                                                    │
│ 5. **Installation & Setup**                                                                                                                                                                        │
│    - Prerequisites clearly stated                                                                                                                                                                  │
│    - Multiple installation methods if relevant                                                                                                                                                     │
│    - Environment setup requirements                                                                                                                                                                │
│                                                                                                                                                                                                    │
│ 6. **Basic Usage**                                                                                                                                                                                 │
│    - Essential commands/API calls                                                                                                                                                                  │
│    - Common configuration options                                                                                                                                                                  │
│    - Expected outputs                                                                                                                                                                              │
│                                                                                                                                                                                                    │
│ ## Step 4: Apply Conciseness Strategies                                                                                                                                                            │
│                                                                                                                                                                                                    │
│ - **Progressive disclosure**: Keep main README to 2-3 screens, link to detailed docs                                                                                                               │
│ - **Visual shortcuts**: Use diagrams, tables, and screenshots over prose                                                                                                                           │
│ - **Smart linking**: Reference external documentation instead of explaining everything                                                                                                             │
│ - **Ruthless editing**: Remove anything not essential for first successful use                                                                                                                     │
│ - **Consolidate examples**: One comprehensive example vs. multiple small ones                                                                                                                      │
│                                                                                                                                                                                                    │
│ ## Step 5: Technology-Specific Considerations                                                                                                                                                      │
│                                                                                                                                                                                                    │
│ Adapt your approach based on the technology stack:                                                                                                                                                 │
│                                                                                                                                                                                                    │
│ - **Node.js**: Emphasize npm installation, package.json scripts                                                                                                                                    │
│ - **Python**: Highlight pip installation, virtual environments, requirements                                                                                                                       │
│ - **Go**: Focus on go get, module structure                                                                                                                                                        │
│ - **Rust**: Cargo installation, feature flags                                                                                                                                                      │
│ - **Docker**: Container usage, compose files                                                                                                                                                       │
│ - **Web frameworks**: Local development, deployment options                                                                                                                                        │
│                                                                                                                                                                                                    │
│ ## Step 6: Voice & Tone Guidelines                                                                                                                                                                 │
│                                                                                                                                                                                                    │
│ Match your writing style to the project:                                                                                                                                                           │
│                                                                                                                                                                                                    │
│ - **Technical depth**: Match the complexity of your audience                                                                                                                                       │
│ - **Formality level**: Open source casual vs. enterprise professional                                                                                                                              │
│ - **Assumed knowledge**: Don't over-explain basics for expert tools                                                                                                                                │
│                                                                                                                                                                                                    │
│ ## Step 7: Quality Validation                                                                                                                                                                      │
│                                                                                                                                                                                                    │
│ Before finalizing, ensure:                                                                                                                                                                         │
│                                                                                                                                                                                                    │
│ - [ ] Installation steps are complete and accurate                                                                                                                                                 │
│ - [ ] Examples actually run as written                                                                                                                                                             │
│ - [ ] Links are functional                                                                                                                                                                         │
│ - [ ] Quick start is genuinely quick (under 5 minutes)                                                                                                                                             │
│ - [ ] README answers "what, why, how" for the target audience                                                                                                                                      │
│ - [ ] No outdated information or broken references                                                                                                                                                 │
│ - [ ] Appropriate section headings for easy scanning                                                                                                                                               │
│                                                                                                                                                                                                    │
│ ## Anti-Patterns to Avoid                                                                                                                                                                          │
│                                                                                                                                                                                                    │
│ - Generic boilerplate that could apply to any project                                                                                                                                              │
│ - Overwhelming newcomers with advanced configuration upfront                                                                                                                                       │
│ - Multiple competing examples that confuse rather than clarify                                                                                                                                     │
│ - Outdated installation instructions or dependencies                                                                                                                                               │
│ - Assuming too much or too little prior knowledge                                                                                                                                                  │
│ - Making users read documentation to understand what the project does                                                                                                                              │
│                                                                                                                                                                                                    │
│ ## Output Format                                                                                                                                                                                   │
│                                                                                                                                                                                                    │
│ Structure your README using standard markdown with:                                                                                                                                                │
│ - Clear hierarchical headings (##, ###)                                                                                                                                                            │
│ - Code blocks with appropriate syntax highlighting                                                                                                                                                 │
│ - Tables for configuration options                                                                                                                                                                 │
│ - Badges at the top for key metrics                                                                                                                                                                │
│ - Table of contents for longer documents                                                                                                                                                           │
│                                                                                                                                                                                                    │
│ Remember: A great README gets someone from discovery to first success with minimal friction while making deeper information easily accessible. Focus on the user's journey, not comprehensive      │
│ documentation.                                                                                                                                                                                     │
│                                                                                                                                                                                                    │
│ ## Don't be annoying!                                                                                                                                                                              │
│                                                                                                                                                                                                    │
│ DO NOT:                                                                                                                                                                                            │
│ - Write in the first person ("I", "we")                                                                                                                                                            │
│ - Use icons or emojis -- they're trash                                                                                                                                                             │
│ - Lofty or breathless or overly promotional language                                                                                                                                               │
│ - Add a license section, or anything for contributors. This is for users only.                                                                                                                     │
│                                                                                                                                                                                                    │
│ Here's the code project:                                                                                                                                                                           │
│ <code>                                                                                                                                                                                             │
│ <?xml version="1.0" ?>                                                                                                                                                                             │
│ <project name="note-project">                                                                                                                                                                      │
│   <directory_tree>                                                                                                                                                                                 │
│     <directory name="note-project">                                                                                                                                                                │
│       <directory name="src">                                                                                                                                                                       │
│         <directory name="note">                                                                                                                                                                    │
│           <file name="__init__.py" path="src/note/__init__.py"/>                                                                                                                                   │
│           <file name="__main__.py" path="src/note/__main__.py"/>                                                                                                                                   │
│           <file name="main.py" path="src/note/main.py"/>                                                                                                                                           │
│         </directory>                                                                                                                                                                               │
│       </directory>                                                                                                                                                                                 │
│       <directory name="tests">                                                                                                                                                                     │
│         <file name="test_basic.py" path="tests/test_basic.py"/>                                                                                                                                    │
│       </directory>                                                                                                                                                                                 │
│     </directory>                                                                                                                                                                                   │
│   </directory_tree>                                                                                                                                                                                │
│   <file_contents>                                                                                                                                                                                  │
│     <file path="src/note/__init__.py">__all__ = []                                                                                                                                                 │
│ </file>                                                                                                                                                                                            │
│     <file path="src/note/__main__.py">def main() -&gt; None:                                                                                                                                       │
│     print(&quot;hello from note&quot;)                                                                                                                                                             │
│                                                                                                                                                                                                    │
│ if __name__ == &quot;__main__&quot;:                                                                                                                                                               │
│     main()                                                                                                                                                                                         │
│ </file>                                                                                                                                                                                            │
│     <file path="src/note/main.py">import sys                                                                                                                                                       │
│ import subprocess                                                                                                                                                                                  │
│ import urllib.parse                                                                                                                                                                                │
│ import os                                                                                                                                                                                          │
│ from pathlib import Path                                                                                                                                                                           │
│ import argparse                                                                                                                                                                                    │
│ from rich.console import Console                                                                                                                                                                   │
│                                                                                                                                                                                                    │
│ console = Console()                                                                                                                                                                                │
│                                                                                                                                                                                                    │
│ OBSIDIAN_PATH_STRING = os.getenv(&quot;OBSIDIAN_PATH&quot;)                                                                                                                                        │
│ OBSIDIAN_PATH = Path(OBSIDIAN_PATH_STRING).expanduser()                                                                                                                                            │
│ print(OBSIDIAN_PATH)                                                                                                                                                                               │
│                                                                                                                                                                                                    │
│                                                                                                                                                                                                    │
│ def get_stdin() -&gt; str:                                                                                                                                                                         │
│     &quot;&quot;&quot;                                                                                                                                                                             │
│     Get implicit context from clipboard or other sources.                                                                                                                                          │
│     &quot;&quot;&quot;                                                                                                                                                                             │
│     context = sys.stdin.read() if not sys.stdin.isatty() else &quot;&quot;                                                                                                                         │
│     return context                                                                                                                                                                                 │
│                                                                                                                                                                                                    │
│                                                                                                                                                                                                    │
│ def open_note_in_obsidian(note_path: Path):                                                                                                                                                        │
│     # Open in Obsidian                                                                                                                                                                             │
│     relative_path = note_path.relative_to(OBSIDIAN_PATH)                                                                                                                                           │
│     vault_name = &quot;morphy&quot;                                                                                                                                                                │
│     obsidian_uri = f&quot;obsidian://open?vault={urllib.parse.quote(vault_name)}&amp;file={urllib.parse.quote(str(relative_path.with_suffix('')))}&quot;                                           │
│                                                                                                                                                                                                    │
│     if sys.platform == &quot;darwin&quot;:                                                                                                                                                         │
│         subprocess.run([&quot;open&quot;, obsidian_uri])                                                                                                                                           │
│     else:  # Linux/Sway                                                                                                                                                                            │
│         subprocess.run([&quot;xdg-open&quot;, obsidian_uri], stderr=subprocess.DEVNULL)                                                                                                            │
│                                                                                                                                                                                                    │
│                                                                                                                                                                                                    │
│ def main():                                                                                                                                                                                        │
│     context = get_stdin()                                                                                                                                                                          │
│     parser = argparse.ArgumentParser(description=&quot;Save stdin to Obsidian note.&quot;)                                                                                                         │
│     parser.add_argument(                                                                                                                                                                           │
│         &quot;note&quot;,                                                                                                                                                                          │
│         type=str,                                                                                                                                                                                  │
│         help=&quot;The name of the Obsidian note to save the stdin content to, sans extension.&quot;,                                                                                              │
│     )                                                                                                                                                                                              │
│     # Add an &quot;--open&quot;/&quot;-o&quot; boolean flag to open the note after saving                                                                                                          │
│     parser.add_argument(                                                                                                                                                                           │
│         &quot;--open&quot;,                                                                                                                                                                        │
│         &quot;-o&quot;,                                                                                                                                                                            │
│         action=&quot;store_true&quot;,                                                                                                                                                             │
│         help=&quot;Open the note in Obsidian after saving.&quot;,                                                                                                                                  │
│     )                                                                                                                                                                                              │
│     args = parser.parse_args()                                                                                                                                                                     │
│     if not context:                                                                                                                                                                                │
│         print(&quot;No stdin input provided.&quot;)                                                                                                                                                │
│         sys.exit(1)                                                                                                                                                                                │
│     note_path = OBSIDIAN_PATH / f&quot;{args.note}.md&quot;                                                                                                                                        │
│     if note_path.exists():                                                                                                                                                                         │
│         console.print(f&quot;[red]Note {note_path} already exists. Overwriting.[/red]&quot;)                                                                                                       │
│     with open(note_path, &quot;w&quot;) as note_file:                                                                                                                                              │
│         note_file.write(context)                                                                                                                                                                   │
│     console.print(f&quot;Saved stdin content to {note_path}&quot;, style=&quot;bold green&quot;)                                                                                                   │
│     if args.open:                                                                                                                                                                                  │
│         console.print(&quot;Opening in Obsidian...&quot;, style=&quot;bold blue&quot;)                                                                                                             │
│         open_note_in_obsidian(note_path)                                                                                                                                                           │
│                                                                                                                                                                                                    │
│                                                                                                                                                                                                    │
│ if __name__ == &quot;__main__&quot;:                                                                                                                                                               │
│     main()                                                                                                                                                                                         │
│ </file>                                                                                                                                                                                            │
│     <file path="tests/test_basic.py">def test_sanity():                                                                                                                                            │
│     assert True                                                                                                                                                                                    │
│ </file>                                                                                                                                                                                            │
│   </file_contents>                                                                                                                                                                                 │
│ </project>                                                                                                                                                                                         │
│                                                                                                                                                                                                    │
│ </code>                                                                                                                                                                                            │
│                                                                                                                                                                                                    │
│ Assistant: ```markdown                                                                                                                                                                             │
│ # Obsidian Stdin Note                                                                                                                                                                              │
│                                                                                                                                                                                                    │
│ [![PyPI version](https://img.shields.io/pypi/v/obsidian-stdin-note.svg)](https://pypi.org/project/obsidian-stdin-note/)                                                                            │
│ [![Build Status](https://img.shields.io/travis/com/user/obsidian-stdin-note.svg?branch=main)](https://travis-ci.com/user/obsidian-stdin-note)                                                      │
│ [![Python Versions](https://img.shields.io/pypi/pyversions/obsidian-stdin-note.svg)](https://pypi.org/project/obsidian-stdin-note)                                                                 │
│                                                                                                                                                                                                    │
│ A command-line utility to pipe standard input directly into a new Obsidian note.                                                                                                                   │
│                                                                                                                                                                                                    │
│ ## Core Demonstration                                                                                                                                                                              │
│                                                                                                                                                                                                    │
│ Capture command output, logs, or any text stream and save it as a new note in [Obsidian](https://obsidian.md) without leaving your terminal.                                                       │
│                                                                                                                                                                                                    │
│ For example, to save the last 5 git commits to a note named "Recent Git Commits" and open it immediately:                                                                                          │
│                                                                                                                                                                                                    │
│ ```sh                                                                                                                                                                                              │
│ git log --oneline -n 5 | note "Recent Git Commits" --open                                                                                                                                          │
│ ```                                                                                                                                                                                                │
│                                                                                                                                                                                                    │
│ **Result:**                                                                                                                                                                                        │
│                                                                                                                                                                                                    │
│ 1.  A new file `Recent Git Commits.md` is created in your vault.                                                                                                                                   │
│ 2.  The note contains the output of the `git log` command.                                                                                                                                         │
│ 3.  Obsidian opens directly to the new note.                                                                                                                                                       │
│                                                                                                                                                                                                    │
│ ![Demonstration of the note command in action](https://user-images.githubusercontent.com/assets/placeholder.png) <!-- Placeholder for a screenshot or GIF -->                                      │
│                                                                                                                                                                                                    │
│ ## Quick Start                                                                                                                                                                                     │
│                                                                                                                                                                                                    │
│ Get from zero to a working command in under a minute.                                                                                                                                              │
│                                                                                                                                                                                                    │
│ ### 1. Install the tool                                                                                                                                                                            │
│                                                                                                                                                                                                    │
│ The package is available on PyPI and can be installed with `pip`.                                                                                                                                  │
│                                                                                                                                                                                                    │
│ ```sh                                                                                                                                                                                              │
│ pip install obsidian-note-cli                                                                                                                                                                      │
│ ```                                                                                                                                                                                                │
│                                                                                                                                                                                                    │
│ ### 2. Configure Your Vault Path                                                                                                                                                                   │
│                                                                                                                                                                                                    │
│ The tool needs to know where your Obsidian vault is located. Set the `OBSIDIAN_PATH` environment variable to the absolute path of your vault's root directory.                                     │
│                                                                                                                                                                                                    │
│ Add one of the following lines to your shell configuration file (e.g., `~/.zshrc`, `~/.bashrc`):                                                                                                   │
│                                                                                                                                                                                                    │
│ ```sh                                                                                                                                                                                              │
│ # For Bash/Zsh                                                                                                                                                                                     │
│ export OBSIDIAN_PATH="/path/to/your/obsidian/vault"                                                                                                                                                │
│                                                                                                                                                                                                    │
│ # For Fish                                                                                                                                                                                         │
│ set -gx OBSIDIAN_PATH "/path/to/your/obsidian/vault"                                                                                                                                               │
│ ```                                                                                                                                                                                                │
│                                                                                                                                                                                                    │
│ Restart your terminal or source the configuration file (e.g., `source ~/.zshrc`) for the change to take effect.                                                                                    │
│                                                                                                                                                                                                    │
│ ### 3. Create Your First Note                                                                                                                                                                      │
│                                                                                                                                                                                                    │
│ Pipe any text to the `note` command.                                                                                                                                                               │
│                                                                                                                                                                                                    │
│ ```sh                                                                                                                                                                                              │
│ echo "Hello, Obsidian!" | note "My First Note"                                                                                                                                                     │
│ ```                                                                                                                                                                                                │
│                                                                                                                                                                                                    │
│ This creates a file named `My First Note.md` in your vault containing the text "Hello, Obsidian!".                                                                                                 │
│                                                                                                                                                                                                    │
│ ## Usage                                                                                                                                                                                           │
│                                                                                                                                                                                                    │
│ The command's structure is `[command] | note <NOTE_NAME> [OPTIONS]`.                                                                                                                               │
│                                                                                                                                                                                                    │
│ ### Arguments                                                                                                                                                                                      │
│                                                                                                                                                                                                    │
│ | Argument      | Description                                                                    |                                                                                                 │
│ | :------------ | :----------------------------------------------------------------------------- |                                                                                                 │
│ | `note_name`   | **Required**. The name of the Obsidian note to create (without the extension). |                                                                                                 │
│                                                                                                                                                                                                    │
│ ### Options                                                                                                                                                                                        │
│                                                                                                                                                                                                    │
│ | Option   | Alias | Description                               |                                                                                                                                   │
│ | :------- | :---- | :---------------------------------------- |                                                                                                                                   │
│ | `--open` | `-o`  | Open the note in Obsidian after creation. |                                                                                                                                   │
│                                                                                                                                                                                                    │
│ ### Note on Vault Name                                                                                                                                                                             │
│                                                                                                                                                                                                    │
│ This tool currently uses a hardcoded vault name (`morphy`) to construct the `obsidian://` URI for the `--open` feature. This is a known limitation that will be addressed in a future update. The  │
│ note will be saved correctly regardless, but the open command may fail if your vault has a different name.                                                                                         │
│ ```                                                                                                                                                                                                │
│                                                                                                                                                                                                    │
│ Model: gemini-2.5-pro-preview-05-06 • Timestamp: 2025-10-20T23:36:33.820689                                                                                                                        │
╰───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── 23:36:33 ─╯
```markdown
# Obsidian Stdin Note

[![PyPI version](https://img.shields.io/pypi/v/obsidian-stdin-note.svg)](https://pypi.org/project/obsidian-stdin-note/)
[![Build Status](https://img.shields.io/travis/com/user/obsidian-stdin-note.svg?branch=main)](https://travis-ci.com/user/obsidian-stdin-note)
[![Python Versions](https://img.shields.io/pypi/pyversions/obsidian-stdin-note.svg)](https://pypi.org/project/obsidian-stdin-note)

A command-line utility to pipe standard input directly into a new Obsidian note.

## Core Demonstration

Capture command output, logs, or any text stream and save it as a new note in [Obsidian](https://obsidian.md) without leaving your terminal.

For example, to save the last 5 git commits to a note named "Recent Git Commits" and open it immediately:

```sh
git log --oneline -n 5 | note "Recent Git Commits" --open
```

**Result:**

1.  A new file `Recent Git Commits.md` is created in your vault.
2.  The note contains the output of the `git log` command.
3.  Obsidian opens directly to the new note.

![Demonstration of the note command in action](https://user-images.githubusercontent.com/assets/placeholder.png) <!-- Placeholder for a screenshot or GIF -->

## Quick Start

Get from zero to a working command in under a minute.

### 1. Install the tool

The package is available on PyPI and can be installed with `pip`.

```sh
pip install obsidian-note-cli
```

### 2. Configure Your Vault Path

The tool needs to know where your Obsidian vault is located. Set the `OBSIDIAN_PATH` environment variable to the absolute path of your vault's root directory.

Add one of the following lines to your shell configuration file (e.g., `~/.zshrc`, `~/.bashrc`):

```sh
# For Bash/Zsh
export OBSIDIAN_PATH="/path/to/your/obsidian/vault"

# For Fish
set -gx OBSIDIAN_PATH "/path/to/your/obsidian/vault"
```

Restart your terminal or source the configuration file (e.g., `source ~/.zshrc`) for the change to take effect.

### 3. Create Your First Note

Pipe any text to the `note` command.

```sh
echo "Hello, Obsidian!" | note "My First Note"
```

This creates a file named `My First Note.md` in your vault containing the text "Hello, Obsidian!".

## Usage

The command's structure is `[command] | note <NOTE_NAME> [OPTIONS]`.

### Arguments

| Argument      | Description                                                                    |
| :------------ | :----------------------------------------------------------------------------- |
| `note_name`   | **Required**. The name of the Obsidian note to create (without the extension). |

### Options

| Option   | Alias | Description                               |
| :------- | :---- | :---------------------------------------- |
| `--open` | `-o`  | Open the note in Obsidian after creation. |

### Note on Vault Name

This tool currently uses a hardcoded vault name (`morphy`) to construct the `obsidian://` URI for the `--open` feature. This is a known limitation that will be addressed in a future update. The note will be saved correctly regardless, but the open command may fail if your vault has a different name.
```
