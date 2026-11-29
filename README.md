# lib-prct

Biblioteka referencyjnych operacji percepcji robotycznej, niezależna od ROS 2, GUI i sprzętu. Wersja rozwojowa.

Obsługuje jawne kontrakty ramek RGB, głębi w metrach i LWIR (kelwiny lub surowe jednostki), statystyki poprawnych próbek oraz deterministyczne parowanie czasowe na wspólnym zegarze.

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
```

Dostępny jest model otworkowy do projekcji i odtwarzania punktu 3D z głębi osiowej. Brak obsługi urządzeń, automatycznej estymacji kalibracji, korekcji dystorsji, rejestracji między sensorami i walidacji fizycznej. Nie jest sterownikiem bezpieczeństwa. Kod własny: Apache-2.0. Publikacja wydania pozostaje odrębną decyzją.
