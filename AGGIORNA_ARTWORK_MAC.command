#!/bin/zsh
cd "$(dirname "$0")"
python3 -m pip install -r requirements-artwork.txt
python3 scarica_artwork_wiki.py --max 0
