# Spolszczenie gry Wyrmsun 5.3.6 (Steam, CrossOver na macOS)

## Instalacja

1. Zamknij grę.
2. Otwórz Terminal, wpisz `bash` i spację, przeciągnij do okna plik `Zainstaluj spolszczenie.command` i naciśnij Enter. Instalator sam znajdzie grę w CrossOverze.
3. Uruchom grę i wybierz **Options > Gameplay Options > Translation > Polski**.
4. Uruchom grę ponownie.

Możesz też kliknąć plik dwukrotnie, ale macOS może zablokować plik pobrany z internetu. Jeśli system zapyta, czy Terminal może używać danych innych aplikacji, zezwól.

Jeśli instalator nie znajdzie gry, podaj jej folder jako drugi element: w Terminalu, po ścieżce instalatora, wstaw spację i przeciągnij folder gry.

## Po aktualizacji gry lub sprawdzeniu plików w Steam

Uruchom instalator jeszcze raz. Steam przywraca wtedy oryginalne pliki.

## Usuwanie

Uruchom tak samo `Odinstaluj spolszczenie.command`. Oryginalne pliki wrócą z kopii w folderze gry `spolszczenie_kopia`.

## Co zostaje po angielsku

- dzieła literackie w encyklopedii (Edda, sagi i podobne, około 310 tysięcy znaków),
- większość nazw miejsc i imion oraz obce tytuły zadań,
- kilka komunikatów wpisanych na stałe w program, np. cele „… must survive” i „Own the … settlement” na mapie.

W grze wieloosobowej wszyscy gracze powinni mieć te same pliki, więc przed grą z osobami bez spolszczenia lepiej je odinstalować.

## Dla rozwijających tłumaczenie

- `zrodla/tlumaczenia/*.txt`: tłumaczenia w postaci `numer|tekst`, numery opisuje `zrodla/ids.json`; `*.kv` to nazwy w postaci `oryginał=tłumaczenie`.
- `zrodla/narzedzia/build.py` składa z nich katalog `pliki/`. Skrypty mają wpisane na stałe ścieżki robocze `/tmp/w` (`g` to pliki gry 5.3.6, `tr` tłumaczenia).
- `zrodla/narzedzia/pl.js` tłumaczy teksty składane przez silnik gry.

Teksty pochodzą z gry Wyrmsun (GPL 2, autor Andrettin), więc tłumaczenie jest dostępne na tej samej licencji. To nieoficjalne spolszczenie.
