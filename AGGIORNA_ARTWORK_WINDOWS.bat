@echo off
cd /d "%~dp0"
py -m pip install -r requirements-artwork.txt
py scarica_artwork_wiki.py --max 0
pause
