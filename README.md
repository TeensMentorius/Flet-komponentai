# Mygtuko komponentas ir jo būsenos (Flet)

Šioje užduotyje kursite **mygtuko komponentą**: vieną funkciją, kuri pagal
nurodytą *variantą* ir *būseną* grąžina skirtingai atrodantį mygtuką.

Lentelė (grid'as) jau paruošta. Jums reikia parašyti tik funkciją
`mygtukas(tekstas, variantas, busena)` faile `main.py`.

Štai kaip turi atrodyti rezultatas:

![Pavyzdys](pavyzdys.png)

| Variantai (eilutės) | Būsenos (stulpeliai) |
|---|---|
| `primary` | `default` – įprasta |
| `secondary` | `hover` – pelė virš mygtuko |
| `secondary_neutral` | `active` – mygtukas paspaustas |
| `tertiary` | `focused` – pasirinktas klaviatūra (Tab) |
| `tertiary_neutral` | `disabled` – išjungtas |

---

## 1. Kaip parsisiųsti kodą per GitHub Desktop

1. Įsidiekite [GitHub Desktop](https://desktop.github.com/) ir prisijunkite
   (arba spauskite *Skip this step*, jei paskyros neturite).
2. Viršuje spauskite **File → Clone repository…**
3. Pasirinkite skirtuką **URL** ir įklijuokite šios puslapio nuorodą
   (ją matote naršyklės adreso juostoje).
4. Laukelyje **Local path** pasirinkite aplanką, kur išsaugoti projektą.
5. Spauskite **Clone**.
6. Atidarykite projektą savo redaktoriuje: **Repository → Open in Visual Studio Code**
   (arba tiesiog atidarykite aplanką VS Code / PyCharm).

> Jei mokytojas vėliau papildys užduotį, GitHub Desktop'e spauskite
> **Fetch origin**, o po to **Pull origin** – gausite naujausią versiją.

## 2. Kaip paleisti

Reikia Python 3.10 ar naujesnio. Terminale (projekto aplanke):

```bash
pip install -r requirements.txt
python main.py
```

Atsidarys langas su lentele. Kol funkcija neparašyta, visur matysite pilką užrašą **TODO**.

## 3. Ką daryti

Atidarykite `main.py` ir susiraskite funkciją `mygtukas` (pažymėta `TODO`).
Joje rasite patarimus. Trumpai:

1. Pasirinkite numatytąsias reikšmes: `fonas`, `teksto_spalva`, `remelis`.
2. Su `if / elif` pakeiskite jas pagal `variantas` ir `busena`.
3. Grąžinkite `ft.Container` su tekstu viduje.
4. Spalvos jau paruoštos failo viršuje (`VIOLETINE`, `FONAS_HOVER`, `FOKUSAS` ir t. t.).

Dirbkite po vieną eilutę: pirmiausia `primary`, paleiskite, palyginkite su
paveikslėliu, tada `secondary` ir t. t.

## 4. Papildoma užduotis (kas greitai baigė)

Padarykite tikrą, „gyvą“ mygtuką: funkciją `gyvas_mygtukas(tekstas, variantas)`,
kuri pati keičia išvaizdą, kai užvedate pelę (`on_hover`) ar paspaudžiate
(`on_click`). Pabandykite pakartotinai panaudoti savo funkciją `mygtukas`!

> Pastaba: Flet nemoka piešti punktyrinio rėmelio, todėl `focused` būsenoje
> naudojame ištisinį oranžinį rėmelį.
