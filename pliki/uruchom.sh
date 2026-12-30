#!/bin/bash
# uruchom.sh instaluj|usun [folder gry]
set -u
tryb="$1"; tu="$(cd "$(dirname "$0")" && pwd)"
wzor="steamapps/common/Wyrmsun"
gry=()
dodaj() { if [ -f "$1/data/defines.txt" ] && [ -d "$1/interface" ]; then gry+=("$1"); fi; }
if [ -n "${2:-}" ]; then
	dodaj "$2"
else
	shopt -s nullglob
	for b in "$HOME/Library/Application Support/CrossOver/Bottles"/*/drive_c; do
		for s in "$b/Program Files (x86)/Steam" "$b/Program Files/Steam" "$b/SteamLibrary"; do dodaj "$s/$wzor"; done
	done
fi
koniec() { echo; if [ -t 0 ]; then read -r -p "Naciśnij Enter, aby zamknąć." _; fi; exit "$1"; }
if [ ${#gry[@]} -eq 0 ]; then
	echo "Nie znalazłem gry Wyrmsun."
	echo "Otwórz Terminal, wpisz bash i spację, przeciągnij ten plik, dodaj spację, przeciągnij folder gry i naciśnij Enter."
	echo "Folder gry znajdziesz w Steam: Wyrmsun > Zarządzaj > Przeglądaj pliki lokalne."
	koniec 1
fi
kod=0
for g in "${gry[@]}"; do /usr/bin/perl "$tu/instaluj.pl" "$tryb" "$g" || kod=1; done
if [ $kod -eq 0 ] && [ "$tryb" = instaluj ]; then
	echo
	echo "Teraz uruchom grę i wybierz: Options > Gameplay Options > Translation > Polski."
	echo "Potem uruchom grę ponownie, żeby przetłumaczyły się wszystkie teksty."
fi
koniec $kod
