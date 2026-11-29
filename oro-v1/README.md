# Oroboro Launcher (`oro`)

A simple command-line launcher that turns source files or folders into runnable apps with minimal manual steps.

## What it automates (from past Oroboro / VisionOS work)

Typical manual steps this replaces:

1. **Wrong file names** — files saved as `index.html.txt` or `indelx.html` instead of proper extensions. (Fix names first, or the detector may miss them.)
2. **No Xcode project** — many Swift snippets had no `.xcodeproj`. The script detects Swift and can do a basic compile; for full VisionOS you still need a project once.
3. **HTML not served / JS not loaded** — Relay-style pages that need a local server so scripts load correctly.
4. **Opening Xcode GUI every time** — uses `xcodebuild` + Simulator from the command line.
5. **Choosing destination** — tries Apple Vision Pro simulator first, falls back to iOS.

## Setup on your Mac

1. Copy the `oro` script to a permanent location:
   ```bash
   mkdir -p ~/bin
   cp /path/to/oro ~/bin/oro
   chmod +x ~/bin/oro
   ```
2. Add to PATH (if not already):
   ```bash
   echo 'export PATH="$HOME/bin:$PATH"' >> ~/.zshrc
   source ~/.zshrc
   ```
3. Usage:
   ```bash
   oro .                  # detect and run current folder
   oro /path/to/project   # specific folder
   oro index.html         # single HTML file
   ```

## Supported types

- **HTML** → starts a local Python HTTP server on port 8000
- **Python** → runs `main.py`, `app.py`, or the given `.py` file
- **Xcode / Swift / VisionOS** → `xcodebuild` for simulator + opens Simulator

## Notes

- Requires Xcode command-line tools for Swift/VisionOS (`xcode-select --install`).
- Vision Pro simulator must be installed via Xcode.
- For real Vision Pro device install, build then use Xcode Devices window (still the simplest reliable path).
- This is a starting point; the Pip Window bot is also building a more complete version in its workspace.

Place this folder wherever you like on the Mac and run `./oro`.
