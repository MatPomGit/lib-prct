# Kontrakt API

Zobacz `contracts/api.json`. RGB: próbki uint8, kanały RGB przeplatane; głębia w metrach; LWIR w K albo raw_count bez automatycznej konwersji. Czas w ns na jawnym zegarze. Niepoprawne próbki głębi i LWIR są pomijane w statystykach, mianownik obejmuje wszystkie próbki. Parowanie wymaga wspólnego zegara, jednej tożsamości sensora na strumień i jawnej tolerancji.

`CameraIntrinsics(fx, fy, cx, cy)` obsługuje wyłącznie obraz rektyfikowany. `deproject(u, v, depth_m)` przyjmuje głębię osiową Z, nie odległość radialną. `project(x,y,z)` zwraca piksel. Układ kamery: X w prawo, Y w dół, Z do przodu. Nie szacuje parametrów ani nie kompensuje dystorsji.
