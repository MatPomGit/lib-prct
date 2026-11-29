# Komponenty

`lib_prct.Frame` waliduje metadane i próbki; `measure_quality` raportuje zakres, średnią i udział poprawnych próbek; `pair_frames` dobiera chronologicznie pary bez ponownego użycia ramki. Algorytm zachłanny nie optymalizuje globalnej funkcji kosztu.

`CameraIntrinsics` to cztery parametry modelu otworkowego oraz dwie bezpośrednie funkcje projekcji i deprojekcji. Nie wymaga zależności numerycznych.
