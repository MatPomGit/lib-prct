# lib-prct

Biblioteka referencyjnych operacji percepcji robotycznej, niezależna od ROS 2, GUI i sprzętu. Wersja 0.1.0 w rozwoju.

Obsługuje jawne kontrakty ramek RGB, głębi w metrach i LWIR (kelwiny lub surowe jednostki), statystyki poprawnych próbek oraz deterministyczne parowanie czasowe na wspólnym zegarze.

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
```

Brak obsługi urządzeń, przestrzennej rejestracji, kalibracji radiometrycznej i walidacji fizycznej. Nie jest sterownikiem bezpieczeństwa. Licencja i publikacja wydania pozostają do zatwierdzenia.
