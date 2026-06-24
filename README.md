# Screen Cat Companion

Screen Cat Companion is a small animated desktop companion for Windows. It is a decorative virtual pet that appears above normal application windows and lives on the user's screen while they work.

Milestone 0 creates the project structure and basic package placeholders. The first visible MVP will use Python and PySide6 to create a transparent, frameless, always-on-top window with a placeholder cat drawing.

## Install

From Windows PowerShell:

```powershell
cd screen-cat-companion
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If PowerShell blocks activation scripts, run this for the current shell and try activation again:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
```

## Run

Because this project uses a `src` layout, set `PYTHONPATH` before running the module:

```powershell
$env:PYTHONPATH = "src"
python -m screen_cat.main
```

## Current MVP Scope

- Clean Python project structure.
- PySide6 dependency declaration.
- Placeholder package modules for the pet window, behavior, personality, and cursor tracking.

## Intentionally Not Included Yet

- AI, Ollama, or chatbot behavior.
- Text-to-speech.
- Browser extensions.
- Complex automation.
- Cursor chasing or rich personality behaviors.
- Transparent overlay implementation.
- Dragging and close menu behavior.
- Final sprite artwork.

## Next Milestone

Milestone 2 should add a basic behavior loop: idle, walk, sleep, and watch cursor.
