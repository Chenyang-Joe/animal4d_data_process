#!/bin/bash

TARGET_DIR="$1"

if [ -z "$TARGET_DIR" ]; then
    echo "Usage: $0 <target_directory>"
    exit 1
fi

if [ ! -d "$TARGET_DIR" ]; then
    echo "Error: $TARGET_DIR is not a directory"
    exit 1
fi

for dir in "$TARGET_DIR"/*/; do
    [ -d "$dir" ] || continue
    echo "Removing folder: $(basename "$dir")"
    rm -rf "$dir"
done
