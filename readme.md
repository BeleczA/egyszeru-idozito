Hallgató: Belecz Áron (Neptun: KLQO0J)

Feladat leírása:
Egy egyszerű visszaszámláló alkalmazás készítése, amely lehetővé teszi a felhasználó számára, hogy manuálisan vagy előre beállított értékekkel indítson időzítőt. A program megjeleníti a hátralévő időt, az indítás pontos idejét, hangjelzést ad a lejáratkor, és kilistázza az utolsó három időzítést formázottan.

Modulok és használt függvények:
- `ba_format_ido` modul:
  - `ba_format_ido(masodperc)`: Másodpercből perc-mp formátum.

- `ba_idozito` modul:
  - `BAIdozito` osztály:
    - `__init__(self, label, root)`
    - `indit(self, masodperc)`
    - `szamlal(self)`

- `main.py`:
  - `start_timer()`: manuális indítás
  - `auto_start(seconds)`: előre beállított indítás
  - GUI elemek létrehozása (entry, label, gombok stb.)

Osztály(ok):
- `BAIdozito`: a visszaszámlálást kezelő osztály.
