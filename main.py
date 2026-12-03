# ============================================================
#  Užduotis – Mygtuko komponentas ir jo būsenos (Flet 1.x)
#
#  Lentelė (grid'as) jau paruošta:
#    eilutės   = mygtuko variantai (primary, secondary, ...)
#    stulpeliai = būsenos (default, hover, active, ...)
#
#  JŪSŲ UŽDUOTIS: parašyti funkciją mygtukas(tekstas, variantas, busena)
#  (žemiau, pažymėta TODO). Ji turi grąžinti mygtuką, kuris atrodo
#  taip, kaip paveikslėlyje pavyzdys.png.
#
#  Paleidimas:  pip install -r requirements.txt
#               python main.py
# ============================================================

import flet as ft

# --- Spalvų paletė (naudokite šias konstantas savo funkcijoje) ---
VIOLETINE = "#4B3CC4"          # pagrindinė (primary) spalva
VIOLETINE_HOVER = "#5F51D9"    # šviesesnė – kai pelė virš mygtuko
VIOLETINE_ACTIVE = "#2C1A9E"   # tamsesnė – kai mygtukas paspaustas
FONAS_HOVER = "#F4F2FD"        # labai šviesus fonas užvedus pelę
FONAS_ACTIVE = "#E7E4FB"       # šiek tiek tamsesnis fonas paspaudus
TAMSUS_TEKSTAS = "#1F1F1F"     # „neutral“ variantų tekstas ir rėmelis
FOKUSAS = "#E07800"            # oranžinis fokuso rėmelis
ISJUNGTAS_FONAS = "#EEEEEE"    # disabled būsenos fonas
ISJUNGTAS_REMELIS = "#DADADA"  # disabled būsenos rėmelis
ISJUNGTAS_TEKSTAS = "#A6A6A6"  # disabled būsenos tekstas

# --- Variantai ir būsenos (tokius tekstus gaus jūsų funkcija) ---
VARIANTAI = ["primary", "secondary", "secondary_neutral", "tertiary", "tertiary_neutral"]
BUSENOS = ["default", "hover", "active", "focused", "disabled"]

# Antraštės, kurios rodomos lentelėje
VARIANTU_PAVADINIMAI = {
    "primary": "Primary",
    "secondary": "Secondary",
    "secondary_neutral": "Secondary\nneutral",
    "tertiary": "Tertiary",
    "tertiary_neutral": "Tertiary\nneutral",
}
BUSENU_PAVADINIMAI = {
    "default": "Default",
    "hover": "Hover",
    "active": "Active/pressed",
    "focused": "Focused",
    "disabled": "Disabled",
}

LANGELIO_PLOTIS = 150   # vieno stulpelio plotis
ANTRASTES_PLOTIS = 110  # kairiojo stulpelio (variantų pavadinimų) plotis


# ============================================================
#  TODO: parašykite mygtuko komponentą
# ============================================================
def mygtukas(tekstas, variantas, busena):
    """
    Grąžina vieną mygtuką (ft.Container), kuris atrodo pagal
    nurodytą variantą ir būseną.

    tekstas   – užrašas mygtuke, pvz. "Button label"
    variantas – vienas iš VARIANTAI, pvz. "secondary"
    busena    – viena iš BUSENOS, pvz. "hover"

    Patarimai:
      1. Susikurkite tris kintamuosius su numatytomis reikšmėmis:
         fonas, teksto_spalva, remelis (pvz. fonas = None reiškia „be fono“).
      2. if / elif sakiniais pakeiskite juos pagal variantą ir būseną.
         Pradėkite nuo "primary" eilutės, paleiskite programą,
         pasitikrinkite ir tik tada eikite prie kitos eilutės.
      3. Būsena "disabled" visiems variantams atrodo vienodai –
         ją patogu patikrinti pačią pirmą.
      4. Būsena "focused" – tokia pati kaip default, tik su
         oranžiniu rėmeliu ft.Border.all(2, FOKUSAS).
      5. Pabaigoje grąžinkite ft.Container, pvz.:

         return ft.Container(
             content=ft.Text(tekstas, color=teksto_spalva, size=14),
             bgcolor=fonas,
             border=remelis,                       # ft.Border.all(1, SPALVA) arba None
             border_radius=4,
             width=100,
             height=32,
             alignment=ft.Alignment.CENTER,
         )
    """
    # Kol funkcija neparašyta, rodomas pilkas užrašas „TODO“.
    # Ištrinkite šią eilutę ir parašykite savo kodą.
    return ft.Text("TODO", color=ft.Colors.GREY_400)


# ============================================================
#  Toliau – jau paruoštas lentelės (grid'o) kodas.
#  Čia nieko keisti nereikia.
# ============================================================
def langelis(turinys, plotis):
    """Vienas lentelės langelis – turinys centre."""
    return ft.Container(
        content=turinys,
        width=plotis,
        height=72,
        alignment=ft.Alignment.CENTER,
    )


def antrastes_eilute():
    """Viršutinė eilutė su būsenų pavadinimais."""
    langeliai = [langelis(None, ANTRASTES_PLOTIS)]  # tuščias kampas
    for busena in BUSENOS:
        langeliai.append(
            langelis(
                ft.Text(BUSENU_PAVADINIMAI[busena], size=14, color=ft.Colors.GREY_700),
                LANGELIO_PLOTIS,
            )
        )
    return ft.Row(langeliai, spacing=0)


def varianto_eilute(variantas):
    """Viena eilutė: varianto pavadinimas + po mygtuką kiekvienai būsenai."""
    pavadinimas = ft.Container(
        content=ft.Text(VARIANTU_PAVADINIMAI[variantas], size=14, color=ft.Colors.GREY_700),
        width=ANTRASTES_PLOTIS,
        height=72,
        alignment=ft.Alignment.CENTER_LEFT,
    )
    langeliai = [pavadinimas]
    for busena in BUSENOS:
        langeliai.append(langelis(mygtukas("Button label", variantas, busena), LANGELIO_PLOTIS))
    return ft.Row(langeliai, spacing=0)


def main(page: ft.Page):
    page.title = "Mygtuko būsenos"
    page.bgcolor = ft.Colors.WHITE
    page.padding = 32
    page.scroll = ft.ScrollMode.AUTO

    eilutes = [antrastes_eilute()]
    for variantas in VARIANTAI:
        eilutes.append(varianto_eilute(variantas))

    page.add(ft.Column(eilutes, spacing=0))


ft.run(main)
