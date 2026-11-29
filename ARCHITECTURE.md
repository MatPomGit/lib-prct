# Architektura lib-prct

Pakiet Python niezależny od transportu. Niemutowalne ramki opisują sensor, zegar, czas w nanosekundach, rozmiar, modalność i jednostkę. Funkcje jakości i parowania operują na ramkach bez I/O. Aplikacje odpowiadają za akwizycję i zapis; ROS 2 jest warstwą zewnętrzną. Brak automatycznej konwersji zegarów oraz kalibracji przestrzennej. Obliczenia referencyjne na małych danych, bez deklarowanej wydajności czasu rzeczywistego.
