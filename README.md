# Wound Healing Size Tool

Measures scratch-wound closure in wound healing assay images.

## Repository layout

| Folder | Contents |
| --- | --- |
| `src/` | The Python batch analysis tool (`run_wound_analysis.py`, `wound_tool/`) |
| `docs/` | User manual: [docs/user_manual.md](docs/user_manual.md) |
| `examples/` | Example input images and the tool's output for one well |
| `validation/` | Test images, reported failures, development check images and scripts (kept until the manuscript is final) |
| `original_plos_one/` | The original ImageJ/Fiji macro (2020-2021), its manual and sample images |

The setup and run launchers (`setup_mac.command`, `setup_windows.bat`, `Run_Wound_Analysis.command`, `Run_Wound_Analysis.bat`) stay at the top level so they can be double-clicked.

## Quick start

1. Install Python 3.10-3.14, download this branch (`edits-tool`, **Code > Download ZIP**) and unzip it.
2. Double-click `setup_mac.command` (Mac) or `setup_windows.bat` (Windows) once.
3. Put one plate's images in a folder (`A1_0h.tif`, `A1_6h.tif`, ...), double-click `Run_Wound_Analysis` and choose that folder.

Full instructions, output files and troubleshooting: [docs/user_manual.md](docs/user_manual.md).

## Original ImageJ macro

In `original_plos_one/`: the macro `Wound_healing_size_tool_updated.ijm` and its manual `Manual_Wound_healing_size_tool_updated.pdf`. Earlier releases are kept as zip files for reference only: `Wound_healing_size_tool .zip.zip` (April 2020), `Wound_healing_size_tool.zip` (June 2020, with manual), `Wound_healing_size_tool_updated.zip` (June 2021). `RotateLogo.ijm` / `.zip` is a small logo macro; the `.jpg` / `.tif` files are sample images.
