#!/bin/bash
# run one engine script inside background Blender. Set BLENDER if yours is somewhere else.
cd "$(dirname "$0")"
B="${BLENDER:-$(ls -d "/c/Program Files/Blender Foundation/"*/blender.exe 2>/dev/null | sort -V | tail -1)}"
[ -x "$B" ] || { echo "Blender not found. Install it, or set BLENDER to the full path of the program."; exit 1; }
"$B" -b --factory-startup -P "$@" 2>&1 | grep -v -E 'Failed to remove|^$|Saved|Blender quit|^Blender [0-9]|^Fra:|Time:'
