#!/bin/bash

# ERROR HANDLING 
if [ -z "$1" ]; then
    echo "Usage: ./build.sh <directory>" >&2
    exit 1
fi

if ! command -v pandoc &> /dev/null; then
    echo "ERROR: pandoc is not installed." >&2
    exit 1
fi

if [ ! -d "$1" ]; then
    echo "ERROR: Directory '$1' does not exist." >&2
    exit 1
fi

if ! ls "$1"/*.md &> /dev/null; then
    echo "ERROR: '$1' has no markdown files." >&2
    exit 1
fi

# OUTPUT DIRECTORY
mkdir -p "$1/html"

HEADER=""
FOOTER=""
[ -f "$1/_layout/header.md" ] && HEADER="$1/_layout/header.md"
[ -f "$1/_layout/footer.md" ] && FOOTER="$1/_layout/footer.md"

# (ADDITION 3 & 5)
find "$1" -type f -name "*.md" ! -path "$1/_layout/*" ! -path "$1/html/*" | while read -r a; do
    rel_path="${a#$1/}"
    dir_name=$(dirname "$rel_path")
    b=$(basename "$a" .md)

    if [ "$dir_name" = "." ]; then
        out_dir="$1/html"
        out="$1/html/$b.html"
    else
        out_dir="$1/html/$dir_name"
        out="$1/html/$dir_name/$b.html"
    fi

    mkdir -p "$out_dir"

    # Extract title from the first # Heading
    title=$(grep -m 1 "^# " "$a" | sed 's/^# //' | tr -d '\r')
    if [ -z "$title" ]; then
        title="$b"
    fi

    
    if [ -n "$HEADER" ] && [ -n "$FOOTER" ]; then
        pandoc -s "$HEADER" "$a" "$FOOTER" --metadata title="$title" --to html -o "$out"
    elif [ -n "$HEADER" ]; then
        pandoc -s "$HEADER" "$a" --metadata title="$title" --to html -o "$out"
    elif [ -n "$FOOTER" ]; then
        pandoc -s "$a" "$FOOTER" --metadata title="$title" --to html -o "$out"
    else
        pandoc -s "$a" --metadata title="$title" --to html -o "$out"
    fi

    if [ $? -eq 0 ]; then
        echo "Building: $rel_path --> html/${rel_path%.md}.html (Title: $title)"
    else
        echo "ERROR: Failed to convert $a" >&2
    fi
done

# 
for a in "$1"/*; do
    if [ -f "$a" ] && [[ "$a" != *.md ]]; then
        b=$(basename "$a")
        out="$1/html/$b"
        echo "Copying: $a -> $out"
        cp "$a" "$out"
    fi
done