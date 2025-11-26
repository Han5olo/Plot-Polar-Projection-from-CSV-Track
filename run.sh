#!/bin/bash

INPUT_DIR="input"   # ← set your directory here

for f in "$INPUT_DIR"/*.csv
do
    python make_track.py -folder "$f" -ftype png
done
