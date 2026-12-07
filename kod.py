
import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon, Ellipse
import random
import numpy as np

# Konfiguracja strony Streamlit
st.set_page_config(page_title="Interaktywny Mikołaj", layout="centered")

st.title("🎅 Interaktywny Generator Świętego Mikołaja")
st.write("Dostosuj wygląd Mikołaja, jego otoczenia oraz prezenty dla dzieci za pomocą poniższych paneli!")

# --- PANEL BOCZNY Z OPCJAMI --- 
st.sidebar.header("🎨 Opcje Personalizacji")

# Grzeczność dzieci -> Liczba prezentów
grzecznosc = st.sidebar.slider("Grzeczność dzieci (%)", min_value=0, max_value=100, value=75, step=5)

# Wybór kolorów
kolor_ubrania = st.sidebar.color_picker("Kolor ubrania (czapka, płaszcz)", "#FF0000")
kolor_skory = st.sidebar.color_picker("Kolor skóry", "#FFDAB9")  # peachpuff
kolor_brody = st.sidebar.color_picker("Kolor włosów i brody", "#FFFFFF")

# Opcje worka
typ_worka = st.sidebar.selectbox(
    "Typ worka z prezentami",
    ["Standardowy", "Duży", "Gigantyczny", "Brak worka"]
)
kolor_worka = st.sidebar.color_picker("Kolor worka", "#8B4513") # saddlebrown

# Dodatkowa opcja: Śnieg
ilosc_sniegu = st.sidebar.slider("Ilość płatków śniegu w tle", min_value=10, max_value=300, value=150)

# --- GENEROWANIE OBRAZU --- 
def generuj_grafike():
    # Przygotowanie obszaru rysowania
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_facecolor("midnightblue")

    # Stałe kolory
    bialy = "white"
    czarny = "black"
    zielony = "forestgreen"

    # Funkcja pomocnicza
    def kolo(x, y, r, kolor):
        ax.add_patch(Circle((x, y), r, color=kolor))

    # 1. Śnieg w tle
    random.seed(42)  # stałe ziarno dla stabilnej pozycji płatków przy zmianie suwaków
    for _ in range(ilosc_sniegu):
        x_snieg = random.uniform(0, 10)
        y_snieg = random.uniform(1.2, 10)
        rozmiar = random.choice([0.015, 0.035, 0.05])
        kolo(x_snieg, y_snieg, rozmiar, bialy)

    # 2. Śnieg na ziemi
    ax.add_patch(Rectangle((0, 0), 10, 1.2, color=bialy))

    # 3. Choinka po lewej stronie
    ax.add_patch(Rectangle((1.8, 1.1), 0.4, 0.8, color="saddlebrown"))
    ax.add_patch(Polygon([(0.5, 1.8), (3.5, 1.8), (2.0, 3.8)], color=zielony))
    ax.add_patch(Polygon([(0.8, 3.2), (3.2, 3.2), (2.0, 4.8)], color=zielony))
    ax.add_patch(Polygon([(1.1, 4.4), (2.9, 4.4), (2.0, 5.8)], color=zielony))
    ax.plot(2.0, 5.9, marker="*", color="gold", markersize=18)

    # Bombki
    bombki = [
        (1.2, 2.2, "red"), (2.0, 2.5, "gold"), (2.8, 2.1, "cyan"),
        (1.5, 3.5, "magenta"), (2.5, 3.6, "orange"),
        (1.7, 4.6, "red"), (2.3, 4.7, "yellow")
    ]
    for bx, by, bkolor in bombki:
        kolo(bx, by, 0.12, bkolor)

    # --- PREZENTY POD CHOINKĄ (uzależnione od grzeczności) ---
    # Liczba prezentów: od 0 do 8 w zależności od procentów grzeczności
    liczba_prezentow = int(grzecznosc / 12.5)
    
    kolory_prezentow = ["crimson", "royalblue", "gold", "darkorchid", "orange", "teal", "deeppink", "lime"]
    pozycje_prezentow = [
        (1.0, 1.2, 0.5, 0.5), (2.4, 1.2, 0.6, 0.4), (1.7, 1.2, 0.4, 0.6),
        (0.6, 1.2, 0.4, 0.4), (2.1, 1.2, 0.5, 0.5), (1.3, 1.7, 0.4, 0.4),
        (2.3, 1.6, 0.5, 0.4), (1.8, 1.8, 0.4, 0.3)
    ]

    for idx in range(min(liczba_prezentow, len(pozycje_prezentow))):
        px, py, pw, ph = pozycje_prezentow[idx]
        kolor_p = kolory_prezentow[idx % len(kolory_prezentow)]
        # Paczka
        ax.add_patch(Rectangle((px, py), pw, ph, color=kolor_p))
        # Wstążka pozioma
        ax.add_patch(Rectangle((px, py + ph/2.3), pw, ph/6, color="yellow" if kolor_p != "gold" else "red"))
        # Wstążka pionowa
        ax.add_patch(Rectangle((px + pw/2.3, py), pw/6, ph, color="yellow" if kolor_p != "gold" else "red"))

    # 4. Worek z prezentami
    if typ_worka != "Brak worka":
        wielkosc_skala = 1.0
        if typ_worka == "Duży":
            wielkosc_skala = 1.2
        elif typ_worka == "Gigantyczny":
            wielkosc_skala = 1.4
            
        # Główna część worka z przesunięciem skali
        ax.add_patch(Ellipse((7.4, 3.6), 2.8 * wielkosc_skala, 3.8 * wielkosc_skala, color=kolor_worka))
        ax.add_patch(Ellipse((6.7, 5.2), 1.2 * wielkosc_skala, 0.8 * wielkosc_skala, angle=-30, color=kolor_worka))
        ax.add_patch(Ellipse((7.1, 5.4), 1.0 * wielkosc_skala, 0.7 * wielkosc_skala, color=kolor_worka))
        ax.add_patch(Ellipse((6.9, 4.9), 0.5 * wielkosc_skala, 0.2 * wielkosc_skala, angle=15, color="gold"))

    # 5. Nogi Mikołaja
    ax.add_patch(Rectangle((3.8, 1.4), 0.7, 1.0, color=kolor_ubrania))
    ax.add_patch(Rectangle((5.5, 1.4), 0.7, 1.0, color=kolor_ubrania))
    ax.add_patch(Rectangle((3.5, 1.0), 1.0, 0.6, color=czarny))
    ax.add_patch(Rectangle((5.5, 1.0), 1.0, 0.6, color=czarny))

    # 6. Tułów (Czerwony strój)
    ax.add_patch(Ellipse((5, 3.8), 3.6, 4.2, color=kolor_ubrania))

    # 7. Ramiona i Rękawiczki
    kolo(3.1, 4.4, 0.65, kolor_ubrania)
    kolo(6.9, 4.4, 0.65, kolor_ubrania)
    kolo(2.8, 3.9, 0.35, bialy) # Rękawiczki
    kolo(3.0, 3.95, 0.18, bialy)
    kolo(7.2, 3.9, 0.35, bialy)
    kolo(7.0, 3.95, 0.18, bialy)

    # Pas i klamra
    ax.add_patch(Rectangle((3.3, 3.1), 3.4, 0.5, color=czarny))
    ax.add_patch(Rectangle((4.6, 3.05), 0.8, 0.6, color="gold"))
    ax.add_patch(Rectangle((4.8, 3.2), 0.4, 0.3, color=czarny))

    # 8. Włosy, Uszy i Głowa
    kolo(3.8, 6.4, 0.45, kolor_brody)
    kolo(3.7, 6.0, 0.4, kolor_brody)
    kolo(6.2, 6.4, 0.45, kolor_brody)
    kolo(6.3, 6.0, 0.4, kolor_brody)
    kolo(3.7, 6.1, 0.22, kolor_skory)
    kolo(6.3, 6.1, 0.22, kolor_skory)
    kolo(5, 6.1, 1.2, kolor_skory)

    # 9. Broda (warstwowa z wybranym kolorem)
    ax.add_patch(Ellipse((5, 5.3), 2.2, 1.8, color=kolor_brody))
    for bx, by, br in [(4.3, 5.2, 0.5), (5.7, 5.2, 0.5), (5.0, 4.7, 0.6), (4.7, 4.9, 0.5), (5.3, 4.9, 0.5)]:
        kolo(bx, by, br, kolor_brody)

    # Oczy, nos, policzki, usta
    kolo(4.6, 6.4, 0.11, czarny)
    kolo(5.4, 6.4, 0.11, czarny)
    kolo(5, 6.0, 0.22, "salmon")
    kolo(4.2, 6.2, 0.16, "pink")
    kolo(5.8, 6.2, 0.16, "pink")
    ax.add_patch(Ellipse((5, 5.65), 0.35, 0.15, color="crimson"))
    ax.add_patch(Ellipse((5, 5.72), 0.35, 0.12, color=kolor_brody))

    # Czapka Mikołaja
    ax.add_patch(Polygon([(3.7, 6.9), (6.3, 6.9), (5.5, 8.8)], color=kolor_ubrania))
    ax.add_patch(Rectangle((3.6, 6.8), 2.8, 0.4, color=bialy))
    kolo(5.5, 8.8, 0.35, bialy)

    # Guziki
    for y_guzik in [2.3, 4.1, 4.5]:
        kolo(5, y_guzik, 0.11, bialy)

    # Napis Świąteczny
    ax.text(5, 9.4, "Wesołych Świąt!", color="gold", fontsize=22, ha="center", fontweight="bold")

    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    return fig

# Generowanie i wyświetlanie obrazu w głównym oknie
fig = generuj_grafike()
st.pyplot(fig)

# Sekcja z podsumowaniem
st.info(f"🎄 Przy grzeczności dzieci na poziomie **{grzecznosc}%**, pod choinką znalazło się **{int(grzecznosc / 12.5)}** prezentów!")
