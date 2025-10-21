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
