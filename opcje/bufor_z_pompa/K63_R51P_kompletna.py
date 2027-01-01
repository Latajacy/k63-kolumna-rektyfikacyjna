# -*- coding: utf-8 -*-
# =====================================================================
# K63 / R5.1P - wariant badawczy R5.1 z pompa gazowa w buforze, model 3D (FreeCAD)
# Poza buforem wszystko jest jak w R5.1. Zasada pompy: I. Szulman, patent RU 2729618 C1 (Bufor 2020).
# R5.1P: bez palcow i bez wasow; tuleja 85x2 wokol komina, 3 otwory D2, 4 rurki D10x1 do srodka komina,
#        oslona dna z poduszka powietrza 7 mm, wizjer DN50 pochylony o 20 st. (bez plynowskazu).
# Jednostki: mm. Os kolumny: Z. Podloga: Z=0. Limit wysokosci: 2800 (z pelnym OLM 2830).
#
# Uruchomienie: Makro -> Wykonaj.
#   KONTROLA=True ustawione wczesniej w konsoli liczy kolizje bryl (wolniejsze).
#   OLM="PELNY" (w konsoli) buduje rozbudowany modul odbioru; domyslnie "PROSTY".
# R4.2: bufor na kotle, 200 mm sprezynek w kominie D76; jeden uchwyt scienny.
# R4.3: termometr TV w pokrywie skraplacza, ostrzega przed para w odpowietrzeniu.
# R4.4: skraplacz 2 wezownice z karbami, przeliczony na ciepla wode (wylot 55-60 st).
# R4.5: luki skraplacza R>=49 pod rure 15,8/11,8; dlawiki w pokrywie; zawory precyzyjne
#       na odbiorach; zawor spustu kotla; grzalka; dekiel wlewu przyspawany do stozka.
# R4.7: siatki na wyjmowanych wkladkach (pierscien z krzyzakiem) opartych na 3 zaczepach;
#       w kominie bufora wkladka od dolu, blokowana na bagnet.
# R4.8: po audycie: wymiary do ciecia korpusow liczone z modelu
#       (dna i pokrywy D104 / D204 dospawane czolowo do rury), kupic 6 m rury skraplacza,
#       zapas po zaniku wody opisany jako szacunek, wsad min. 35 l (w kotle zostaje 25 l).
# R4.9: blacha 1,5 mm (bufor: dno i pokrywa 3 mm); zamiast zaslepek 8 cali krazek w krocu ucietym
#       na 6 mm; mufa i grzalka G 5/4; na odbiorze przedgonu zwykly zawor kulowy G 1/4.
#       Skraplacz skrocony do 4,5 m zwojow (praca do 2700 W), glowica nizsza o 18 mm.
#       Kieszen T0 to prosta rurka 270 mm, wystajaca ok. 10 mm nad stozek.
#       Opcja do sprawdzenia: 5 pierscieni rozpreznych w zlozu (PIER_TYP: ZABKI, PASEK lub DRUT), domyslnie BRAK; praca na sekcji 2,5 kW.
#
# R5.0: Z1 i Z2 po 690 mm (razem 1340 mm zloza pod OLM), kolumna 2793 mm.
#       Pod kazdym modulem sito stozkowe 50 st. czubkiem w dol na pierscieniu rozpreznym; w Z1 u gory
#       takie samo sito rownolegle pod nim. Stozek z blachy na zlaczu Z1/Z2 usuniety.
#       Czubek sita wystaje ok. 24 mm pod czolo modulu: modulu z sitem nie stawiac na stole.
#
# R5.1: po uwagach z forum: OLM na rurze 63,5 (komin 40x1, daszek D46, jeziorko 12 mm), zaworek serca
#       za chlodnica; w glowicy puszka D88,9 dnem do gory w srodku zwojow; krociec manometru
#       w kotle; plynowskaz ma wlasny dolny krociec w plaszczu, niezalezny od spustu.
#       Pelny OLM zostaje na rurze 104, tez z jeziorkiem 12 mm: +34,5 mm wysokosci.
#       Szeroki prosty OLM na rurze 104 zostal w R5.0.
#
# Moduly od dolu: KOCIOL, BUFOR, Z1, Z2, OLM, Z4, GLOWICA.
# Tylko dwa rozmiary clampow: 2,5 cala (rura 63,5) i 8 cali (rura 204).
# Kazdy modul ma w grupie swoja dolna uszczelke i obejme.
#
# MODEL DO WERYFIKACJI, NIE DOKUMENTACJA WYKONAWCZA.
# Odpowietrzenie glowicy jest stale otwarte - nie montowac na nim zaworu.
# =====================================================================
import math
import FreeCAD as App
import Part
if App.GuiUp:
    import FreeCADGui as Gui

KONTROLA = bool(globals().get("KONTROLA", False))
OLM_TYP = str(globals().get("OLM", "PROSTY")).upper()
if OLM_TYP not in ("PELNY", "PROSTY"):
    raise ValueError("OLM musi miec wartosc 'PELNY' albo 'PROSTY'")
OLM_PROSTY = OLM_TYP == "PROSTY"
POKAZ_ZLOZE = True          # umowne objetosci zloza Henitom (przezroczyste)

# ---------------------------------------------------------------------
# 1. PARAMETRY [mm] - Z lokalne liczone od podstawy modulu
# ---------------------------------------------------------------------
H_LIMIT = 2800.0 if OLM_PROSTY else 2830.0
# clamp 2,5 cala: rura 63,5x1,5, kolnierz 77,5
RO, RI, RF = 63.5 / 2, 60.5 / 2, 77.5 / 2
# clamp 8 cali: rura 204x2, kolnierz 217,5 (bufor, glowica, pokrywa glowicy)
RO2, RI2, RF2 = 102.0, 100.0, 217.5 / 2
KL_G, KL_TG = 2.85, math.tan(math.radians(20.0))   # brzeg kolnierza, stozek 20 st
KR8_H = 6.0                 # krociec 8 cali uciety na 6 mm: rama krazka (dno bufora, pokrywa glowicy)
BL = 1.5                    # blacha den i pokryw OLM i glowicy
GU = 1.6                    # uszczelka po dociagnieciu
SZYJKA = 16.0               # od czola clampu do plaskiej scianki: miejsce na obejme
# kociol
K_STOPA = 100.0             # wysokosc nozek, miejsce na spust
KR, KG = 270.0, 1.5         # blacha kotla 1,5 mm
K_SPOD = 2.0                # krawedz dna nad dolna krawedzia plaszcza
K_DNO, K_V = 1.5, 70.0e6     # dno 1,5 mm; pojemnosc brutto [mm3]
K_SPAD = 14.0               # dno stozkowe, spadek do srodka (ok. 3 stopnie)
K_SP_RO, K_SP_RI = 12.5, 11.0   # spust srodkowy
# gora kotla: wspawany stozek 20 st zamiast plaskiej pokrywy, bez zeber
K_ST_TG = math.tan(math.radians(20.0))
K_ST_G = KG / math.cos(math.radians(20.0))    # grubosc liczona w pionie
K_WLEW_R, K_WLEW_AZ, K_WLEW_H = 195.0, 210.0, 12.7   # wlew: krotki krociec clamp 2,5 cala
# splyw bufora do kotla: krociec z gwintem G 1/4 (D13,16) w stozku, bez rurki
G14_R, G14_RI = 13.16 / 2, 4.0
K_SPL_X = 185.0                               # os krocca
K_POZ_X = 300.0                               # os rurki poziomu cieczy
K_POZ_Z = 20.0                                # dolny krociec: os nad krawedzia dna
K_MAN_R, K_MAN_AZ = 200.0, 150.0              # krociec manometru w stozku
_h = (KR - RI2) * K_ST_TG
_v_gora = math.pi * _h / 3 * (KR ** 2 + KR * RI2 + RI2 ** 2)
_v_dol = math.pi * KR ** 2 * K_SPAD / 3
K_CIECZ = (K_V - _v_gora - _v_dol) / (math.pi * KR ** 2)   # czesc walcowa
# pionowa kieszen sondy T0: promien, azymut, wysokosc czubka nad krawedzia dna
K_T0_R, K_T0_AZ, K_T0_Z, K_T0_RO, K_T0_RI = 200.0, 30.0, 40.0, 5.0, 4.0
K_T0_L = 270.0              # prosta rurka, gora wystaje ok. 10 mm nad stozek
K_H = K_STOPA + K_SPOD + K_CIECZ + (KR - RO2) * K_ST_TG + 19.13   # szyjka clamp 8 cali
K_NAPELN = 55.0             # zalozone maks. napelnienie robocze [l]
K_WSAD_MIN, K_MIN = 35.0, 25.0   # najmniejszy wsad; tyle ma zostac w kotle na koncu [l]
# bufor: dno wprost nad para kotla, pod nim nie ma zadnej drugiej scianki
B_H, B_R, B_RO = 304.0, 75.0, 77.0           # plaszcz: rura 154x2
B_DNO, B_POKR = 3.0, B_H - 21.0              # pokrywa 3 mm; dno 3 mm grzane para z szyjki D200
B_ZL_H, B_ZL_Z = 200.0, B_DNO + 5.0          # zloze w kominie: wysokosc, poczatek
B_KOM_RO, B_KOM_G = 76.1 / 2, 1.5
B_ROWEK = 1.5               # glebokosc rowkow wkladki komina: blokuja obrot, sprezynki trzymaja ja na zaczepach
B_V = 2.684e6               # wymagana objetosc cieczy do krawedzi komina [mm3]
# podgrzewacze bierne: palce parowe otwarte do kotla. 0 = bez palcow.
# Obliczenia: 4 sztuki pokrywaja straty nawet nieizolowanego bufora (ok. 100 W)
# przy ostroznym U=250; 8 sztuk skraca proces o mniej niz 1 min.
P_N = 0                     # wariant z pompa: bez palcow parowych
if P_N not in (0, 4, 8):
    raise ValueError("PALCE musi miec wartosc 0, 4 albo 8")
P_RO, P_RI, P_R = 9.0, 8.0, 57.0
P_AZ = []
# pompa gazowa: tuleja wokol komina, u gory zamknieta pierscieniem, u dolu spawana szczelnie do dna
T_TRO, T_TG = 42.5, 2.0                      # rura 85x2: szczelina 40,5 - 38,05 = 2,45 mm
T_GORA = 230.0                               # gora tulei z pierscieniem
T_OTW_N, T_OTW_R, T_OTW_Z = 3, 1.0, B_DNO + 5.0   # wlot: 3 otwory D2, 5 mm nad dnem, zeby spoina ich nie zalala
# klocki centrujace tuleje: dolny rzad miedzy otworami wlotu, gorny z dala od rurek (wysokosc spodu, azymuty)
DY = ((13.0, (90, 210, 330)), (197.0, (45, 165, 285)))
RU_AZ, RU_RO, RU_RI, RU_R1 = (0, 90, 180, 270), 5.0, 4.0, 16.0   # rurki na srodek zloza, koniec 16 mm od osi
OS_Z1, OS_G, OS_R, OS_AZ = -8.0, 1.0, 98.0, 45.0  # oslona dna: poduszka powietrza 7 mm, otworek D2
# wasy przelewowe: przelew pobiera ciecz z dna, doplyw jest od gory
S_AZ = ()                   # wariant z pompa: bez wasow
S_ZAPAS = 18.0              # krawedz komina ponad wylotem wasow (przelew awaryjny)
B_A_CIECZ = math.pi * (B_R ** 2 - B_KOM_RO ** 2 - T_TRO ** 2 + (T_TRO - T_TG) ** 2)
B_LUSTRO = B_DNO + B_V / B_A_CIECZ   # poziom pelnego bufora = dolna krawedz rurek pompy
B_KOM_Z = B_LUSTRO + S_ZAPAS
B_DEF_R, B_DEF_G, B_DEF_Z, B_DEF_W = 50.0, 1.5, B_KOM_Z + 22.5, 11.0
B_SPUST_Z = 16.5                             # nad obejma clamp 8 cali
# wizjer jak srubunek DIN 11851 DN50: rura 53x1,5, nakretka D92; os opada do srodka o WZ_KAT i mierzy
# nad krawedzia komina, pod daszkiem, w wylot rurki po drugiej stronie. Wyzej wszystko nad lustrem.
WZ_KAT, WZ_AZ, WZ_Z, WZ_L = 20.0, 180.0, 251.0, 35.0    # Z osi na plaszczu; dlugosc szyjki do gwintu
WZ_RO, WZ_RI, WZ_GW, WZ_NAK, WZ_SZ = 26.5, 25.0, 39.0, 46.0, 34.0
B_TB_R, B_TB_AZ, B_TB_Z = 57.0, 90.0, B_DNO + 25.0   # pionowa kieszen sondy TB
if B_DEF_Z + B_DEF_W + B_DEF_G + 10 > B_POKR:
    raise ValueError("Bufor za niski: deflektor za blisko pokrywy")
if B_LUSTRO < B_ZL_Z + B_ZL_H + 6:
    raise ValueError("Przelew musi lezec nad zlozem w kominie")
# zloza
STREFA = 10.0
L_Z = {"Z1": 690.0, "Z2": 690.0, "Z4": 320.0}
Z1_SONDA = 300.0            # "10 polka": 290 mm zloza, ok. 10 polek po 29 mm
# port termometru: wspawana tulejka z gwintem, uszczelka i radelkowana nakretka
T_RO, T_RI, T_L = 7.0, 3.5, 15.0    # tulejka D14, otwor D7, dlugosc od rury
T_NAK_R, T_SONDA_R = 10.0, 3.0      # nakretka D20, sonda D6
SITO_R, SITO_G = 29.8, 1.0   # krazek D59,6; grubosc splotu = 2 druty
SITO_W, SITO_M = 3.0, 0.5   # kupna siatka tkana 304: oczko 3,0, drut 0,5 mm
PIER_RO, PIER_RI, PIER_G = 30.1, 28.5, 3.0   # wkladka D60,2/57, luzno w rurze
# pierscienie rozprezne bez siatki, niespawane: zawracaja ciecz ze sciany do zloza (wysokosc od dolu modulu)
PIER_TYP = "BRAK"            # opcja do sprawdzenia: "ZABKI" obrecz z blachy 0,5, "PASEK" 3x1,5 albo "DRUT" fi 2; "BRAK" = podstawa
PIER_DRUT, PIER_PRZER = 2.0, {"ZABKI": 2.5, "PASEK": 2.35, "DRUT": 1.8}   # srednica drutu, przeciecie po wlozeniu
PIER_ZL = {"Z1": (230.0, 460.0), "Z2": (230.0, 460.0), "Z4": (150.0,)}
# sito stozkowe: kat od poziomu, promien brzegu (lezy na pierscieniu D57,5 w srodku), grubosc w pionie
SS_KAT, SS_R, SS_G = 50.0, 29.8, 1.0 / math.cos(math.radians(50.0))
SS_TG = math.tan(math.radians(SS_KAT))
SS_CZUB = 1.5               # promien otworu po ucieciu czubka (D3, tyle co oczko): luz nad daszkiem prostego OLM ok. 5,6 mm
WOLNE = 4.0                 # wolne miejsce pod plaskim sitem gornym, zeby sprezynki nie zatykaly oczek
ZACZ_L, ZACZ_B = 2.0, 6.0   # zaczep: ile wystaje do srodka, szerokosc
BELKA = 1.5                 # szerokosc belki podpierajacej siatke
CENTR_R1, CENTR_R2, CENTR_N = 17.0, 25.0, 6   # stozek: czubki i wciecia zabkow, liczba
CENTR_TG = 3.5 / 10.25      # spadek stozka do srodka
# OLM
O_H, O_RO, O_G = 114.5, 52.0, 2.0
O_POLKA, O_KOM_Z, O_PRZELEW = 49.0, 67.0, 61.0   # jeziorko 12 mm
O_DASZEK_Z, O_DASZEK_R, O_DASZEK_W = 80.0, 37.0, 3.0
O_SPLYW_R = 41.0
# odbior: gwint zewnetrzny G 1/4 (D13,16), otwor D6 zaczyna sie 0,5 mm ponizej polki
O_ODB_R, O_ODB_RI, O_ODB_Z = 13.16 / 2, 3.0, O_POLKA + 2.5
O_T_Z = 73.0                # sonda miedzy kominem a daszkiem
O_MISA_R, O_MISA_Z, O_MISA_H = 23.0, 29.0, 7.0
PKT3_R, DYSZA_D = 17.5, 2.8     # 3 punkty zraszania pod OLM (dysze na prace 2,5 kW)
# OLM prosty na rurze 63,5: cala ciecz z Z4 splywa z daszka i po scianie do jeziorka,
# nadmiar wraca 3 otworami do srodka komina; para idzie kominem w gore i obok daszka.
# Najwezsze miejsca dla pary: komin 11,3 cm2, obok daszka 12,1 cm2.
OP_H, OP_DNO, OP_KOM_R, OP_KOM_G = 80.0, 16.0, 20.0, 1.0   # wierzch dna, komin 40x1
OP_JEZ, OP_OTW_R = 12.0, 3.0                  # glebokosc jeziorka, promien otworow przelewu
OP_KOM_Z0, OP_KOM_Z, OP_ZEB = 4.0, 36.0, 4.0  # dol i gora komina, glebokosc zabkow u dolu
OP_DASZEK_Z, OP_DASZEK_R, OP_DASZEK_W = 48.0, 23.0, 3.0
OP_ODB_Z, OP_T_Z = OP_DNO + 2.5, 42.0
ODB_SPAD = 120.0                              # pionowy odcinek rurki serca do zaworka
# glowica i skraplacz
G_R, G_POKR = RI2, 217.0         # promien wewnetrzny, spod pokrywy
G_H = G_POKR + KR8_H
G_DNO, G_KOM_Z, G_PRZELEW = SZYJKA + 2, 38.0, 25.0
G_DASZEK_Z, G_DASZEK_R, G_DASZEK_W = 53.0, 42.0, 4.0
# puszka dnem do gory w srodku zwojow: para musi isc miedzy zwojami, a nie srodkiem do odpowietrzenia
PU_RO, PU_G, PU_Z1, PU_Z2 = 88.9 / 2, 2.0, 66.0, 160.0
# skraplacz: rura karbowana DN12 (304/316L) z jednego kawalka, D16/12
W_RO, W_RI, W_SKOK, W_N, W_Z0 = 8.0, 6.0, 18.0, 5.25, 70.0
W_G, W_KARB = 0.15, 4.0      # scianka i skok karbu; karb umowny, zmierzyc kupiona rure
W_M2 = 0.060                # powierzchnia karbowanej scianki z tego modelu [m2/m]
# praca: moc, woda wodociagowa i obieg zamkniety, wylot [st. C]
C_MOC, C_ZIMNA, C_OBIEG, C_WYLOT = 2700.0, 12.0, 45.0, 60.0
W_R = (82.0, 55.0)          # osie zwojow: zewnetrzne w dol, wewnetrzne w gore
W_PRZEJSCIE = 140.0         # kat przejscia miedzy wezownicami u dolu [st]
W_GIECIE = 49.0             # promien luku wyprowadzen; rura z oferty: min. 47 mm
W_SKRET = (0.6, 0.3)        # udzial skretu do srodka w luku wyprowadzenia [rad]
W_WYLOT = 247.0             # koniec rurek nad pokrywa (z lokalne)

# czujnik pary uciekajacej ze skraplacza: pionowo w pokrywie, tuz obok odpowietrzenia
TV_R, TV_AZ, TV_L = 28.0, 90.0, 50.0    # odleglosc od osi, azymut, dlugosc sondy
if TV_R + T_SONDA_R + 5 > W_R[1] - W_RO:
    raise ValueError("Sonda TV za blisko wewnetrznej wezownicy")
if TV_R - T_NAK_R < 10.5 + 5:
    raise ValueError("Nakretka TV za blisko rurki odpowietrzenia")

# poziomy globalne modulow; miedzy modulami jest uszczelka
KOLEJ = ["Z1", "Z2", "OLM", "Z4"]
WYS = dict(L_Z)
WYS["OLM"] = OP_H if OLM_PROSTY else O_H
POZ = {"KOCIOL": 0.0, "BUFOR": K_H + GU}
_z = POZ["BUFOR"] + B_H + GU
for _m in KOLEJ:
    POZ[_m] = _z
    _z += WYS[_m] + GU
POZ["GLOWICA"] = _z
POZ["MOCOWANIE"] = 0.0
# uchwyt scienny: sciana za kolumna, w plaszczyznie y = -U_SCIANA
U_SCIANA = 320.0                              # os kolumny - sciana
U_POZIOMY = (POZ["Z4"] + 170.0,)              # jeden uchwyt, wysoko; dol trzyma kociol
U_ZAKRES = 12.0                               # regulacja +/- w kazda strone
if U_SCIANA < KR + KG + 30:
    raise ValueError("Kociol za blisko sciany")
H_CALK = _z + W_WYLOT       # konce rurek wody, najwyzszy punkt
if H_CALK > H_LIMIT:
    raise ValueError("Kolumna przekracza limit wysokosci")

# ---------------------------------------------------------------------
# 2. FUNKCJE GEOMETRYCZNE
# ---------------------------------------------------------------------
V = App.Vector
OS_O, OS_Z = V(0, 0, 0), V(0, 0, 1)


def bryla(s):
    """Zwraca pojedyncza bryle o dodatniej objetosci (gdy to mozliwe)."""
    if len(s.Solids) == 1:
        s = s.Solids[0]
    if s.Volume < 0:
        s = s.copy()
        s.reverse()
    return s


def obrot(punkty):
    """Bryla obrotowa wokol Z z zamknietego profilu [(r, z), ...]."""
    p = [V(r, 0, z) for r, z in punkty]
    p.append(p[0])
    f = Part.Face(Part.makePolygon(p))
    return bryla(f.revolve(OS_O, OS_Z, 360))


def walec(r, z1, z2, x=0.0, y=0.0):
    return Part.makeCylinder(r, z2 - z1, V(x, y, z1), OS_Z)


def rura(ro, ri, z1, z2, x=0.0, y=0.0):
    return bryla(walec(ro, z1, z2, x, y).cut(walec(ri, z1 - 1, z2 + 1, x, y)))


def walec_x(r, x1, x2, z):
    return Part.makeCylinder(r, x2 - x1, V(x1, 0, z), V(1, 0, 0))


def rura_x(ro, ri, x1, x2, z):
    return bryla(walec_x(ro, x1, x2, z).cut(walec_x(ri, x1 - 1, x2 + 1, z)))


def pudlo(x1, x2, y1, y2, z1, z2):
    return Part.makeBox(x2 - x1, y2 - y1, z2 - z1, V(x1, y1, z1))


def az(s, kat):
    """Kopia ksztaltu obrocona o azymut wokol osi Z."""
    s = s.copy()
    if kat:
        s.rotate(OS_O, OS_Z, kat)
    return s


def przebicie(r, r_wewn, r_zewn, z, kat):
    """Narzedzie: otwor promieniowy przez jedna scianke plaszcza."""
    return az(walec_x(r, math.sqrt(r_wewn ** 2 - r ** 2) - 2, r_zewn + 2, z), kat)


def krociec(r_plaszcza, ro, ri, z, x_konc, kat):
    """Krociec przelotowy dosuniety do walcowego plaszcza z zewnatrz."""
    x0 = math.sqrt(r_plaszcza ** 2 - ro ** 2) - 2
    s = walec_x(ro, x0, x_konc, z).cut(
        [walec_x(ri, x0 - 1, x_konc + 1, z),
         walec(r_plaszcza, z - ro - 3, z + ro + 3)])
    return az(bryla(s), kat)


def port_termometru(modul, nazwa, r_rury, z, kat, dl_sondy, opis):
    """Port jak w handlu: tulejka, uszczelka, nakretka oraz sonda D6."""
    a = r_rury + T_L                            # koniec tulejki
    b = a + 4.0                                 # koniec nakretki
    nak = walec_x(T_NAK_R, r_rury + 6, b, z).cut(
        [walec_x(T_RO, r_rury + 5, a + 2, z), walec_x(T_SONDA_R + 0.2, a, b + 1, z)])
    usz = walec_x(T_RO, a, a + 2, z).cut(walec_x(T_SONDA_R, a - 1, a + 3, z))
    son = walec_x(T_SONDA_R, b + 1 - dl_sondy, b + 1, z)
    dodaj(modul, "PORT_" + nazwa, krociec(r_rury, T_RO, T_RI, z, a, kat), STAL,
          opis="Tulejka z gwintem wspawana w rure: " + opis)
    dodaj(modul, "USZCZELKA_" + nazwa, az(usz, kat), GUMA,
          opis="Uszczelka silikonowa lub PTFE na sondzie")
    dodaj(modul, "NAKRETKA_" + nazwa, az(nak, kat), ZOLTY,
          opis="Nakretka radelkowana, dociska uszczelke")
    dodaj(modul, "SONDA_" + nazwa, az(son, kat), CZERW,
          opis="Sonda D6 x %g mm (np. DS18B20)" % dl_sondy)


def port_w_pokrywie(modul, nazwa, x, y, z, dl_sondy, opis):
    """Te same czesci co w porcie bocznym, ale pionowo na plaskiej pokrywie (gora na z)."""
    a = z + T_L                                 # koniec tulejki
    b = a + 4.0                                 # koniec nakretki
    dodaj(modul, "PORT_" + nazwa, rura(T_RO, T_RI, z, a, x, y), STAL,
          opis="Tulejka z gwintem wspawana w pokrywe: " + opis)
    dodaj(modul, "USZCZELKA_" + nazwa, rura(T_RO, T_SONDA_R, a, a + 2, x, y), GUMA,
          opis="Uszczelka silikonowa lub PTFE na sondzie")
    dodaj(modul, "NAKRETKA_" + nazwa, walec(T_NAK_R, z + 6, b, x, y).cut(
        [walec(T_RO, z + 5, a + 2, x, y), walec(T_SONDA_R + 0.2, a, b + 1, x, y)]),
        ZOLTY, opis="Nakretka radelkowana, dociska uszczelke")
    dodaj(modul, "SONDA_" + nazwa, walec(T_SONDA_R, b + 1 - dl_sondy, b + 1, x, y), CZERW,
          opis="Sonda D6 x %g mm (np. DS18B20)" % dl_sondy)


def dlawik(modul, nazwa, x, y, z, opis):
    """Uszczelnienie calej rury karbowanej w pokrywie: tulejka, miekki pierscien, nakretka.
    Rura przechodzi bez laczenia; pierscien zatrzymuje pare, nie wode."""
    dodaj(modul, "TULEJA_" + nazwa, rura(13, W_RO, z, z + 14, x, y), STAL,
          opis=opis + ". Tulejka z gwintem wspawana w pokrywe")
    dodaj(modul, "USZCZELKA_" + nazwa, rura(13, W_RO, z + 14, z + 18, x, y), GUMA,
          opis="Miekki pierscien (EPDM lub silikon), 4 mm: sciska go nakretka")
    dodaj(modul, "NAKRETKA_" + nazwa, walec(17, z + 5, z + 21, x, y).cut(
        [walec(13, z + 4, z + 18, x, y), walec(W_RO + 0.3, z + 17, z + 22, x, y)]), ZOLTY,
        opis="Nakretka dlawika")


def zawor_kul():
    """Zawor kulowy G 1/4 wzdluz osi X (0..40), dzwignia rownolegle do osi, w strone +Z."""
    z = bryla(walec_x(10.5, 0, 40, 0).fuse([walec(5, 0, 20, 20, 0), pudlo(16, 65, -5, 5, 17, 20)]))
    return bryla(z.cut([walec_x(3, -1, 41, 0), walec_x(G14_R, -1, 12, 0),
                        walec_x(G14_R, 28, 41, 0)]))


def zawor_igl():
    """Zaworek precyzyjny G 1/4 wzdluz osi X (0..40), pokretlo w strone +Z."""
    z = bryla(walec_x(10.5, 0, 40, 0).fuse([walec(4, 0, 24, 20, 0), walec(9, 22, 32, 20, 0)]))
    return bryla(z.cut([walec_x(3, -1, 41, 0), walec_x(G14_R, -1, 12, 0),
                        walec_x(G14_R, 28, 41, 0)]))


def okrag(r, srodek, kier):
    return Part.Wire([Part.makeCircle(r, srodek, kier)])


def lico(druty):
    """Plaskie lico z otworami; pierwszy drut jest obrysem zewnetrznym."""
    return Part.makeFace(druty, "Part::FaceMakerBullseye").Faces[0]


def kolnierz(ro, rf, z, k):
    """Punkty profilu kolnierza clamp; czolo na z, k=+1 material nad czolem."""
    return [(rf, z), (rf, z + k * KL_G), (ro, z + k * (KL_G + (rf - ro) * KL_TG))]


def uszczelka(ri, rf):
    """Uszczelka clamp pod modulem (uproszczona, bez wargi centrujacej)."""
    return rura(rf - 0.75, ri, -GU, 0)


def obejma(ro, rf):
    """Obejma clamp, uproszczona do jednej bryly z przecieciem i uszami."""
    zc, rl, rz = -GU / 2, ro + 1.5, rf + 0.4

    def h(r):
        return GU / 2 + KL_G + 0.3 + (rz - r) * KL_TG
    H = h(rl) + 2.0
    s = obrot([(rl, zc + h(rl)), (rz, zc + h(rz)), (rz, zc - h(rz)),
               (rl, zc - h(rl)), (rl, zc - H), (rz + 6, zc - H),
               (rz + 6, zc + H), (rl, zc + H)])
    s = bryla(s.fuse(pudlo(rz + 2, rz + 18, -10, 10, zc - H, zc + H)))
    return bryla(s.cut([pudlo(rl - 5, rz + 30, -3, 3, zc - H - 1, zc + H + 1),
                        Part.makeCylinder(4.2, 40, V(rz + 12, -20, zc), V(0, 1, 0))]))


def punkty3(obr):
    """3 punkty na promieniu dzielacym przekroj na rowne pola."""
    return [(PKT3_R * math.cos(math.radians(obr + 120 * i)),
             PKT3_R * math.sin(math.radians(obr + 120 * i))) for i in range(3)]


# --- wektory jako krotki, tylko do obliczania sciezek ---
def dod(a, b, k=1.0):
    return (a[0] + k * b[0], a[1] + k * b[1], a[2] + k * b[2])


def skal(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def skal_w(a, k):
    return (a[0] * k, a[1] * k, a[2] * k)


def wekt(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def jedn(a):
    d = math.sqrt(skal(a, a))
    return (a[0] / d, a[1] / d, a[2] / d)


def luk(p, a, b, r):
    """Luk styczny od kierunku a do b: (srodek, normalna, kat, punkt pol., koniec)."""
    n = jedn(dod(b, a, -skal(a, b)))
    fi = math.acos(max(-1.0, min(1.0, skal(a, b))))

    def pkt(t):
        return dod(dod(p, n, r * (1 - math.cos(t))), a, r * math.sin(t))
    return dod(p, n, r), wekt(a, n), fi, pkt(fi / 2), pkt(fi)


def dobra(s, v_ocz):
    try:
        return (len(s.Solids) == 1 and s.isValid()
                and abs(abs(s.Volume) - v_ocz) < 0.01 * v_ocz)
    except Exception:
        return False


def pierwsza_dobra(metody, v_ocz, nazwa):
    """Kolejne metody OCC az do poprawnej bryly o oczekiwanej objetosci."""
    for m in metody:
        try:
            s = m()
        except Exception:
            continue
        if dobra(s, v_ocz):
            return bryla(s)
    raise RuntimeError("Nie udalo sie zbudowac: " + nazwa)


def rurka_gieta(p0, kier, r_giecia, dlug, nazwa, ro=W_RO, ri=W_RI):
    """Rurka gieta (domyslnie wymiary skraplacza): luki przez kierunki 'kier' i prosta.
    Zwraca (bryla, punkt poczatku odcinka prostego, kierunek)."""
    odc, p, l_calk = [], p0, 0.0
    for a, b in zip(kier[:-1], kier[1:]):
        c, n, fi, pm, pk = luk(p, a, b, r_giecia)
        odc.append((p, a, c, n, fi, pm, pk))
        l_calk += r_giecia * fi
        p = pk
    d = kier[-1]
    k = dod(p, d, dlug)
    l_calk += dlug

    def przekroj(q, a):
        return lico([okrag(ro, V(*q), V(*a)), okrag(ri, V(*q), V(*a))])

    def sciezka():
        e = [Part.Arc(V(*o[0]), V(*o[5]), V(*o[6])).toShape() for o in odc]
        e.append(Part.makeLine(V(*p), V(*k)))
        return Part.Wire(e)

    def segmenty():
        cz = [bryla(przekroj(o[0], o[1]).revolve(
            V(*o[2]), V(*o[3]), math.degrees(o[4]))) for o in odc]
        w = dod(k, p, -1)
        cz.append(bryla(przekroj(p, d).extrude(V(*w))))
        return bryla(cz[0].fuse(cz[1:]))

    def przeciagniecie():
        return bryla(sciezka().makePipe(przekroj(p0, kier[0])))

    v = math.pi * (ro ** 2 - ri ** 2) * l_calk
    return pierwsza_dobra([segmenty, przeciagniecie], v, nazwa), p, d


def os_skraplacza():
    """Os calej rury jako gesta lista punktow: wyjscie z pokrywy -> zwoje zewnetrzne
    w dol -> przejscie -> zwoje wewnetrzne w gore -> pokrywa. Zwraca (punkty, [(x, y), (x, y)])."""
    def polowa(r, lustro, kat, skret):
        """Od dolu zwojow do konca rury nad pokrywa. Luk ma staly promien W_GIECIE:
        rura wznosi sie i zarazem skreca do srodka, zeby zmiescic sie pod pokrywa."""
        zwoj, ds, up = math.hypot(2 * math.pi * r, W_SKOK), 0.5, (0.0, 0.0, 1.0)
        n, a = int(zwoj * W_N / ds), 2 * math.pi * W_N
        pk = [(r * math.cos(a * i / n), r * math.sin(a * i / n),
               W_Z0 + W_SKOK * W_N * i / n) for i in range(n + 1)]
        p = pk[-1]
        t = jedn((-math.sin(a) * 2 * math.pi * r, math.cos(a) * 2 * math.pi * r, W_SKOK))
        while True:
            u = dod(up, t, -t[2])               # skladowa pionowa prostopadla do rury
            if math.sqrt(skal(u, u)) < ds / W_GIECIE:
                break
            u = jedn(u)
            f = skret * (1 - math.asin(t[2]) / (math.pi / 2))
            k = dod(skal_w(u, math.cos(f)), jedn(wekt(up, t)), math.sin(f))
            t = jedn(dod(t, k, ds / W_GIECIE))
            p = dod(p, t, ds)
            pk.append(p)
        if p[2] > G_POKR:
            raise ValueError("Luk wyprowadzenia skraplacza nie miesci sie pod pokrywa")
        m = int((W_WYLOT - p[2]) / ds)
        pk += [(p[0], p[1], p[2] + (W_WYLOT - p[2]) * i / m) for i in range(1, m + 1)]
        ca, sa, zn = math.cos(kat), math.sin(kat), -1.0 if lustro else 1.0
        return [(x * ca - zn * y * sa, x * sa + zn * y * ca, z) for x, y, z in pk]

    fi, (r0, r1) = math.radians(W_PRZEJSCIE), W_R
    zew, wew = polowa(r0, False, 0.0, W_SKRET[0]), polowa(r1, True, -fi, W_SKRET[1])
    dz, dol = W_SKOK * fi / (2 * math.pi), []
    for i in range(1, 300):                     # gladkie przejscie styczne do obu wezownic
        u = i / 300.0
        r, a = r0 + (r1 - r0) * (3 * u * u - 2 * u ** 3), -fi * u
        dol.append((r * math.cos(a), r * math.sin(a), W_Z0 + dz * (u * u - u)))
    return zew[::-1] + dol + wew, [zew[-1][:2], wew[-1][:2]]


def rura_karbowana(os_rury, z_gladka, ro=W_RO, dno=W_RI + W_G, g=W_G, karb=W_KARB):
    """Rura karbowana wzdluz osi jako jedna bryla. Powyzej z_gladka scianka jest gladka.
    Kazde pol karbu (grzbiet - dno) to osobny plat stozkowy; zaokraglen karbu nie ma."""
    sm = [0.0]
    for p, q in zip(os_rury[:-1], os_rury[1:]):
        sm.append(sm[-1] + math.dist(p, q))
    n = 2 * int(round(sm[-1] / karb))         # liczba polowek karbu, parzysta
    pk, j = [], 0
    for i in range(n + 1):
        x = sm[-1] * i / n
        while j < len(sm) - 2 and sm[j + 1] < x:
            j += 1
        u = (x - sm[j]) / (sm[j + 1] - sm[j])
        pk.append(tuple(a + (b - a) * u for a, b in zip(os_rury[j], os_rury[j + 1])))
    # ramki przenoszone rownolegle: rura sie nie skreca
    ramki, e = [], (1.0, 0.0, 0.0)
    if abs(jedn(dod(pk[1], pk[0], -1))[0]) > 0.9:       # rura zaczyna sie wzdluz X
        e = (0.0, 1.0, 0.0)
    for i in range(n + 1):
        t = jedn(dod(pk[min(i + 1, n)], pk[max(i - 1, 0)], -1))
        e = jedn(dod(e, t, -skal(e, t)))
        ramki.append((e, wekt(t, e)))

    def promien(k):
        """Promien na granicy polowek: na przemian grzbiet i dno karbu."""
        return dno if k % 2 and pk[k][2] < z_gladka else ro
    rog = ((1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1), (1, 0))
    waga = [1.0, math.sqrt(0.5)] * 4 + [1.0]

    def plat(k, cofniecie):
        bieg = []
        for i in (k, k + 1):
            r, (e1, e2), q = promien(i) - cofniecie, ramki[i], pk[i]
            bieg.append([V(*dod(dod(q, e1, r * c), e2, r * d)) for c, d in rog])
        p = Part.BSplineSurface()
        p.buildFromPolesMultsKnots([[w[u] for w in bieg] for u in range(9)],
                                   [3, 2, 2, 2, 3], [2, 2], [0.0, 0.25, 0.5, 0.75, 1.0],
                                   [0.0, 1.0], False, False, 2, 1,
                                   [[waga[u]] * 2 for u in range(9)])
        return p.toShape()
    pl = [plat(k, c) for c in (0.0, g) for k in range(n)]
    for q, t in ((pk[0], dod(pk[1], pk[0], -1)), (pk[-1], dod(pk[-1], pk[-2], -1))):
        pl.append(lico([okrag(r, V(*q), V(*jedn(t))) for r in (ro, ro - g)]))
    sk = Part.makeShell(pl)
    sk.sewShape()
    s = Part.makeSolid(sk.Shells[0] if sk.Shells else sk)
    if s.Volume < 0:
        s.reverse()
    os_c = Part.BSplineCurve()
    os_c.buildFromPoles([V(*p) for p in pk[::2]])
    return bryla(s), os_c.toShape(), sm[-1]


# ---------------------------------------------------------------------
# 3. DOKUMENT, GRUPY, REJESTRACJA CZESCI
# ---------------------------------------------------------------------
doc = App.newDocument("K63_R51P_OLM_" + OLM_TYP)
CZESCI, BLEDY, GRUPY = [], [], {}
STAL, WODA = (0.74, 0.77, 0.80), (0.20, 0.50, 0.85)
MIEDZ, ZIEL = (0.85, 0.55, 0.25), (0.25, 0.65, 0.40)
CZERW, ZOLTY = (0.80, 0.22, 0.20), (0.92, 0.78, 0.25)
GUMA = (0.95, 0.95, 0.92)
FIOLET, ZLOZE = (0.55, 0.40, 0.70), (0.80, 0.72, 0.55)

OSIE_RUR = {}                # os rury i promien, do kontroli kolizji karbow
KORZEN = doc.addObject("App::DocumentObjectGroup", "K63_R51P_KOLUMNA")
for _i, _m in enumerate(["KOCIOL", "BUFOR"] + KOLEJ + ["GLOWICA", "MOCOWANIE"]):
    GRUPY[_m] = doc.addObject("App::DocumentObjectGroup",
                              "MOD_%02d_%s" % (_i + 1, _m))
    KORZEN.addObject(GRUPY[_m])


def dodaj(modul, nazwa, ksztalt, kolor=STAL, przezr=0, opis=""):
    """Kontrola bryly, przesuniecie na poziom modulu i dodanie do grupy."""
    s = bryla(ksztalt).copy()
    pelna = modul + "_" + nazwa
    if len(s.Solids) != 1 or not s.isValid() or s.Volume <= 0:
        BLEDY.append(pelna)
    s.translate(V(0, 0, POZ[modul]))
    o = doc.addObject("Part::Feature", pelna)
    o.Shape = s
    o.addProperty("App::PropertyString", "Opis", "K63", "Funkcja czesci")
    o.Opis = opis
    GRUPY[modul].addObject(o)
    CZESCI.append(o)
    if App.GuiUp:
        o.ViewObject.ShapeColor = kolor
        o.ViewObject.Transparency = przezr
    return o


def zlacze(modul, ro, ri, rf, opis):
    """Uszczelka i obejma na dolnym zlaczu modulu."""
    dodaj(modul, "USZCZELKA", uszczelka(ri, rf), GUMA, opis="Uszczelka silikonowa " + opis)
    dodaj(modul, "OBEJMA", az(obejma(ro, rf), 60), ZOLTY, opis="Obejma clamp " + opis)


# ---------------------------------------------------------------------
# 4. KOCIOL 70 l brutto: dno stozkowe, walec, stozek gorny
# ---------------------------------------------------------------------
def przesun(s, x, y, z):
    s = s.copy()
    s.translate(V(x, y, z))
    return s


def z_splywu():
    """Poziom gornego konca krocca splywu (od podlogi)."""
    return K_STOPA + K_SPOD + K_CIECZ + (KR - K_SPL_X) * K_ST_TG + 23.0


def buduj_kociol():
    m = "KOCIOL"
    zd = K_STOPA + K_SPOD
    zp = zd + K_CIECZ
    kr = KR + KG
    x_k = 345.0                         # koniec spustu

    def zg(r):                          # spod stozka gornego
        return zp + (KR - r) * K_ST_TG

    # dno: stozek 1,5 mm opadajacy do srodka, spust w najnizszym punkcie
    def zs(r):
        return zd - K_SPAD * (1 - r / KR)
    dno = obrot([(K_SP_RO, zs(K_SP_RO) - K_DNO), (KR, zd - K_DNO), (KR, zd),
                 (K_SP_RO, zs(K_SP_RO))])
    dodaj(m, "DNO_STOZKOWE", dno, opis="Dno 1,5 mm, spadek 14 mm do srodka")

    be = math.radians(2.0)
    kd = (math.cos(be), 0.0, -math.sin(be))
    z0 = zs(0) - K_DNO - 1.0        # luk zaczyna sie pod dnem
    sp, ps, ds = rurka_gieta((0.0, 0.0, z0), [(0.0, 0.0, -1.0), kd], 30.0,
                             x_k / kd[0], "SPUST", K_SP_RO, K_SP_RI)
    sp = bryla(sp.fuse(rura(K_SP_RO, K_SP_RI, z0, zs(0) + 2)))
    nad = obrot([(0, zs(0)), (40, zs(40)), (40, zd + 20), (0, zd + 20)])
    sp = bryla(sp.cut(nad))
    dodaj(m, "SPUST_SRODKOWY", sp, MIEDZ,
          opis="Spust ID22 ze srodka dna, spadek 2 stopnie, bez progu w dnie")

    # nozki: profil 40x40x2 spawany do boku, regulowana stopka M10
    noga = bryla(pudlo(255, 312, -20, 20, 30, 170).cut(
        [walec(kr, 0, 200), pudlo(274, 310, -18, 18, 34, 180),
         walec(5, 25, 40, 292, 0)]))
    stopka = bryla(walec(25, 0, 12, 292, 0).fuse(walec(5, 12, 55, 292, 0)))
    for i, a in enumerate((45, 135, 225, 315)):
        dodaj(m, "NOZKA_%d" % (i + 1), az(noga, a), opis="Profil 40x40x2 spawany do plaszcza")
        dodaj(m, "STOPKA_%d" % (i + 1), az(stopka, a), GUMA, opis="Stopka regulowana M10")

    # jeden port grzalki: mufa G 5/4 cala (gwint uproszczony do otworu D39)
    z_g = zd + 45.0
    plaszcz = rura(kr, KR, K_STOPA, zp)
    otw = [przebicie(19.5, KR, kr, z_g, 90)]
    z_max = zd - K_SPAD / 3 + K_NAPELN * 1e6 / (math.pi * KR ** 2)   # lustro MAX
    z_poz = z_max + 23.0
    z_dol = zd + K_POZ_Z
    otw += [przebicie(4, KR, kr, z, 0) for z in (z_poz, z_dol)]
    dodaj(m, "PLASZCZ", plaszcz.cut(otw), przezr=60,
          opis="Plaszcz ID540x1,5, prosty walec")
    dodaj(m, "MUFA_GRZALKI_G5_4", krociec(kr, 25.0, 19.5, z_g, kr + 30.0, 90), MIEDZ,
          opis="Mufa z gwintem wewnetrznym G 5/4 cala na grzalke 2,5 + 2 kW")

    # poziom cieczy: wlasny krociec w plaszczu u dolu, niezalezny od spustu, i drugi w parze u gory
    dol = rurka_gieta((K_POZ_X - 13.0, 0.0, z_dol), [(1.0, 0.0, 0.0), (0.0, 0.0, 1.0)],
                      13.0, 12.0, "POZIOM_DOL", 5.0, 4.0)[0]
    dol = bryla(dol.fuse(krociec(kr, 5, 4, z_dol, K_POZ_X - 13.0, 0)))
    dodaj(m, "POZIOM_KROCIEC_DOL", dol, opis="Krociec D10x1 w plaszczu, 20 mm nad krawedzia dna")
    gor = rurka_gieta((K_POZ_X - 13.0, 0.0, z_poz), [(1.0, 0.0, 0.0), (0.0, 0.0, -1.0)],
                      13.0, 10.0, "POZIOM_GORA", 5.0, 4.0)[0]
    gor = bryla(gor.fuse(krociec(kr, 5, 4, z_poz, K_POZ_X - 13.0, 0)))
    dodaj(m, "POZIOM_KROCIEC_GORA", gor,
          opis="Krociec D10x1; dolny koniec = MAX %.0f l" % K_NAPELN)
    dodaj(m, "POZIOM_RURKA_PRZEZROCZYSTA",
          rura(7, 5, z_dol + 14, z_max + 8.0, K_POZ_X, 0), WODA, 60,
          "Rurka D14x2 odporna na 100 st. C i alkohol (np. FEP lub PFA), z opaskami")

    # uchwyty na stozku, tuz przy plaszczu: obciazenie idzie prosto w scianke
    zu = zg(250.0) + 75.0
    uch = bryla(Part.makeCylinder(12.5, 150, V(250, -75, zu), V(0, 1, 0)).fuse(
        [walec(6, zp - 10, zu, 250, y) for y in (-50, 50)]))
    uch = bryla(uch.cut(obrot([(150, zp - 40), (kr, zp - 40), (kr, zg(kr) + K_ST_G),
                               (150, zg(150) + K_ST_G)])))
    for i, a in enumerate((120, 300)):
        dodaj(m, "UCHWYT_%d" % (i + 1), az(uch, a), opis="Uchwyt, tylko do pustego kotla")

    # pionowa rurka na sonde: od gory otwarta, na dole zaslepiona
    xt, yt = (K_T0_R * math.cos(math.radians(K_T0_AZ)),
              K_T0_R * math.sin(math.radians(K_T0_AZ)))
    z1, z2 = zd + K_T0_Z, zd + K_T0_Z + K_T0_L
    dodaj(m, "KIESZEN_T0", walec(K_T0_RO, z1, z2, xt, yt).cut(
        [walec(K_T0_RI, z1 + 1.5, z2 + 1, xt, yt)]), CZERW,
        opis="Kieszen D10x1, L270, na sonde D6; wystaje ok. 10 mm nad stozek")

    # krociec manometru wodnego: w parze, waz ma isc najpierw w gore, zeby skropliny wracaly do kotla
    xm, ym = (K_MAN_R * math.cos(math.radians(K_MAN_AZ)),
              K_MAN_R * math.sin(math.radians(K_MAN_AZ)))
    dodaj(m, "KROCIEC_MANOMETRU", rura(5, 4, zg(K_MAN_R) - 6, zg(K_MAN_R) + 34, xm, ym), CZERW,
          opis="Krociec D10x1, L40, na waz do manometru wodnego (U-rurka). Bez zaworu")

    # stozek gorny: jeden arkusz 1,5 mm zwiniety w stozek 20 st
    otw_wl = walec(RI, -40, 40)                 # otwor wlewu prostopadle do blachy
    otw_wl.rotate(OS_O, V(0, 1, 0), 20.0)
    otw_wl.translate(V(K_WLEW_R, 0, zg(K_WLEW_R) + K_ST_G))
    otw_wl = az(otw_wl, K_WLEW_AZ)
    st = obrot([(KR, zp), (kr, zp), (kr, zg(kr) + K_ST_G), (RO2, zg(RO2) + K_ST_G),
                (RO2, zg(RO2))])
    dodaj(m, "STOZEK_GORNY", st.cut([walec(K_T0_RO, zp - 5, zp + 90, xt, yt),
                                     walec(5, zp - 5, zp + 90, K_SPL_X, 0),
                                     walec(5, zp - 5, zp + 90, xm, ym),
                                     otw_wl]), przezr=30,
          opis="Stozek 1,5 mm wspawany w plaszcz, bez zeber")
    dodaj(m, "SZYJKA_CLAMP_8",
          obrot([(RI2, zg(RO2)), (RO2, zg(RO2))] + kolnierz(RO2, RF2, K_H, -1)[::-1]
                + [(RI2, K_H)]),
          opis="Krociec clamp 8 cali; przez otwor D200 myje sie wnetrze")

    # splyw z bufora: krociec z gwintem G 1/4 konczy sie tuz pod stozkiem
    zr, zt, zk = zg(K_SPL_X - G14_R) + K_ST_G + 0.5, z_splywu(), zg(K_SPL_X) - 8.0
    rs = obrot([(G14_RI, zk), (5, zk), (5, zr), (G14_R, zr), (G14_R, zt), (G14_RI, zt)])
    dodaj(m, "KROCIEC_SPLYWU_G1_4", przesun(rs, K_SPL_X, 0, 0), ZIEL,
          opis="Wlot z bufora do kotla, gwint zewnetrzny G 1/4")

    # wlew: krotki krociec clamp przyspawany wprost do stozka, prostopadle do blachy
    def na_stozek(b):
        b = b.copy()
        b.rotate(OS_O, V(0, 1, 0), 20.0)
        b.translate(V(K_WLEW_R, 0, zg(K_WLEW_R) + K_ST_G))
        return az(b, K_WLEW_AZ)
    pod_st = obrot([(0, zp - 60), (kr, zp - 60), (kr, zg(kr) + K_ST_G),
                    (60, zg(60) + K_ST_G), (0, zg(60) + K_ST_G)])
    wl = obrot([(RI, -4), (RO, -4)] + kolnierz(RO, RF, K_WLEW_H, -1)[::-1] + [(RI, K_WLEW_H)])
    dodaj(m, "WLEW_CLAMP", na_stozek(wl).cut(pod_st),
          opis="Krociec spawalniczy clamp 2,5 cala, H=%g, wprost na stozku" % K_WLEW_H)
    zas = obrot([(0, 0)] + kolnierz(RO, RF, 0, 1) + [(0, KL_G + (RF - RO) * KL_TG)])
    for n, b, k, op in (("WLEW_USZCZELKA", uszczelka(RI, RF), GUMA, "Uszczelka silikonowa"),
                        ("WLEW_OBEJMA", obejma(RO, RF), ZOLTY, "Obejma clamp"),
                        ("WLEW_DEKIEL", zas, STAL, "Dekiel: zaslepka clamp")):
        dodaj(m, n, na_stozek(przesun(b, 0, 0, K_WLEW_H + GU)), k, opis=op + " 2,5 cala")

    # zawor spustu na koncu rury D25
    zw = bryla(walec_x(20, -12, 46, 0).fuse([walec(6, 0, 30, 17, 0),
                                             pudlo(11, 85, -8, 8, 28, 32)]))
    zw = bryla(zw.cut([walec_x(K_SP_RI, -13, 47, 0), walec_x(K_SP_RO, -13, 0, 0)]))
    zw = zw.copy()
    zw.rotate(OS_O, V(0, 1, 0), 2.0)
    kon = dod(ps, ds, x_k / kd[0])
    dodaj(m, "ZAWOR_SPUSTU", przesun(zw, *kon), CZERW,
          opis="Zawor kulowy 3/4 cala lub 1 cal na spuscie, uszczelnienie PTFE; w pracy zamkniety")

    # grzalka 2,5 + 2 kW (dwie sekcje na osobnych przewodach), umownie: 3 petle z pretow D8,5
    y0, y1 = kr + 30.0, -120.0
    gz = Part.makeCylinder(19.5, 20, V(0, y0 - 20, z_g), V(0, 1, 0)).fuse(
        [Part.makeCylinder(33, 14, V(0, y0, z_g), V(0, 1, 0)),
         Part.makeCylinder(30, 50, V(0, y0 + 14, z_g), V(0, 1, 0))])
    pr = [(14 * math.cos(math.radians(a)), z_g + 14 * math.sin(math.radians(a)))
          for a in range(0, 360, 60)]
    gz = gz.fuse([Part.makeCylinder(4.25, y0 - 19 - y1, V(x, y1, z), V(0, 1, 0)) for x, z in pr])
    for (xa, za), (xb, zb) in zip(pr[::2], pr[1::2]):
        gz = gz.fuse([Part.makeSphere(4.25, V(x, y1, z)) for x, z in ((xa, za), (xb, zb))]
                     + [Part.makeCylinder(4.25, math.hypot(xb - xa, zb - za), V(xa, y1, za),
                                          V(xb - xa, 0, zb - za))])
    dodaj(m, "GRZALKA_2500_2000W", gz, MIEDZ,
          opis="Grzalka G 5/4 cala, sekcje 2,5 i 2 kW, umownie. Praca na 2,5 kW. Zawsze zakryta: w kotle min. 25 l")


# ---------------------------------------------------------------------
# 5. BUFOR z pompa gazowa: 2,68 l do wylotu rurek
# ---------------------------------------------------------------------
def wizjer(s):
    """Czesc wizjera zbudowana wzdluz X: pochylenie wokol punktu na plaszczu i obrot na azymut."""
    s = s.copy()
    s.rotate(V(B_RO, 0, WZ_Z), V(0, 1, 0), -WZ_KAT)
    return az(s, WZ_AZ)


def buduj_bufor():
    m = "BUFOR"
    bro, gora = B_RO, B_H - 18.0
    zlacze(m, RO2, RI2, RF2, "8 cali")
    tx, ty = (B_TB_R * math.cos(math.radians(B_TB_AZ)),
              B_TB_R * math.sin(math.radians(B_TB_AZ)))
    dodaj(m, "POKRYWA", rura(B_R, RI, B_POKR, gora).cut(
        walec(K_T0_RO, B_POKR - 5, gora + 5, tx, ty)), opis="Pokrywa bufora")
    dodaj(m, "KIESZEN_TB", walec(K_T0_RO, B_TB_Z, gora, tx, ty).cut(
        walec(K_T0_RI, B_TB_Z + 1.5, gora + 1, tx, ty)), CZERW,
        opis="Kieszen D10x1 na sonde D6 w cieczy: przy 83-84 st. konczyc serce")
    dodaj(m, "KROCIEC_GORNY",
          obrot([(RI, gora), (RO, gora)] + kolnierz(RO, RF, B_H, -1)[::-1]
                + [(RI, B_H)]), opis="Wylot pary do Z1, clamp 2,5 cala")
    dodaj(m, "KROCIEC_DOLNY_CLAMP_8",
          obrot([(RI2, 0)] + kolnierz(RO2, RF2, 0, 1) + [(RO2, KR8_H), (RI2, KR8_H)]),
          opis="Krociec clamp 8 cali uciety na 6 mm, w nim krazek dna")
    pl = obrot([(B_KOM_RO, 0), (RI2, 0), (RI2, B_DNO), (bro, B_DNO), (bro, gora), (B_R, gora),
                (B_R, B_DNO), (B_KOM_RO, B_DNO)])
    pl = pl.cut([przebicie(G14_RI, B_R, bro, B_SPUST_Z, 0)]
                + [wizjer(walec_x(WZ_RI, 60.0, bro + 10, WZ_Z))])
    dodaj(m, "KORPUS", pl, przezr=60,
          opis="Rura 154x2 na krazku D200x3; dno od spodu osloniete przed para")
    zo = B_LUSTRO + RU_RI           # os rurek pompy
    kom = rura(B_KOM_RO, B_KOM_RO - B_KOM_G, OS_Z1, B_KOM_Z).cut(
        [az(walec_x(RU_RO, 30, 45, zo), a) for a in RU_AZ])
    dodaj(m, "KOMIN", kom, MIEDZ,
          opis="Komin 76,1x1,5 z wypelnieniem; krawedz jest przelewem awaryjnym")
    # zloze w kominie: przelew spada na jego wierzch
    zg_ = B_ZL_Z + B_ZL_H
    z_w = B_ZL_Z - 5                            # spod wkladki, wysokosc 4 mm
    z_z = z_w + B_ROWEK                         # gora zaczepow = dno rowkow wkladki
    dodaj(m, "WKLADKA_KOMINA",
          pierscien_z_krzyzakiem(z_w, z_w + 4, R_KOM - 0.3, R_KOM - 1.7).cut(
              wyciecia(R_KOM, z_w - 1, z_w + 5) + rowki(R_KOM, z_w - 1, z_z)), MIEDZ,
          opis="Wkladka na bagnet z blokada: po obrocie o 60 st. trzy rowki siadaja na zaczepach")
    for n, a in enumerate((60, 180, 300)):
        dodaj(m, "ZACZEP_KOMINA_%d" % (n + 1), zaczep(R_KOM, z_z - 3, z_z, a), ZOLTY,
              opis="Zaczep bagnetu przyspawany w kominie")
    dodaj(m, "PIERSCIEN_KOMINA_GORNY", rura(R_KOM, R_KOM - 1.5, zg_ + 1, zg_ + 4),
          opis="Pierscien wspawany na stale; pod nim siatka gorna")
    for n, z in (("SITO_KOMINA_DOLNE", B_ZL_Z - 1), ("SITO_KOMINA_GORNE", zg_)):
        si = SITO_KOM.copy()
        si.translate(V(0, 0, z))
        if z < zg_:                             # siatka wkladki ma te same naciecia
            si = si.cut(wyciecia(R_KOM, z - 1, z + 2))
        dodaj(m, n, si, FIOLET, opis="Siatka tkana 304, oczko %g, drut %g" % (SITO_W, SITO_M))
    if POKAZ_ZLOZE:
        dodaj(m, "HENITOM_UMOWNY", walec(R_KOM, B_ZL_Z, zg_), ZLOZE, 75,
              "Sprezynki w kominie, H=%g: najwazniejsza czesc bufora" % B_ZL_H)
    # pompa gazowa: ciecz wchodzi otworami u dolu, para z goracej sciany komina wynosi ja do rurek.
    # Gdy pompa stoi, te same rurki dzialaja jak zwykly przelew z dna bufora.
    tul = rura(T_TRO, T_TRO - T_TG, B_DNO, T_GORA).cut(
        [az(walec_x(T_OTW_R, T_TRO - T_TG - 3, T_TRO + 3, T_OTW_Z), 30 + i * 360.0 / T_OTW_N)
         for i in range(T_OTW_N)])
    dodaj(m, "TULEJA_POMPY", bryla(tul), CZERW, 35,
          "Rura 85x2, L=%.0f; dol spawany szczelnie do dna, 3 otwory D2, 5 mm nad dnem" % (T_GORA - B_DNO))
    dodaj(m, "PIERSCIEN_TULEI", rura(T_TRO - T_TG, B_KOM_RO, T_GORA - 2, T_GORA), CZERW,
          opis="Zamyka szczeline u gory: ciecz i para ida tylko rurkami")
    for i, (zd, a) in enumerate([(z, a) for z, kat in DY for a in kat]):
        dyst = bryla(pudlo(B_KOM_RO - 1, T_TRO - T_TG + 1, -2, 2, zd, zd + 6).cut(
            [walec(B_KOM_RO, zd - 9, zd + 15)]).common(walec(T_TRO - T_TG, zd - 9, zd + 15)))
        dodaj(m, "DYSTANS_%d" % (i + 1), az(dyst, a), ZOLTY,
              opis="Klocek 4x6 na kominie: centruje tuleje, trzyma szczeline 2,45 mm")
    rur = bryla(walec_x(RU_RO, RU_R1, 45, zo).cut(walec_x(RU_RI, RU_R1 - 1, 46, zo))
                .common(walec(B_KOM_RO, zo - 10, zo + 10)))
    for i, a in enumerate(RU_AZ):
        dodaj(m, "RURKA_POMPY_%d" % (i + 1), az(rur, a), ZIEL,
              opis="Rurka D10x1 przez sciane komina: ciecz na srodek zloza, nie na sciane")
    # oslona dna: otwarta tylko otworkiem D2, w srodku zostaje powietrze i odcina para od dna
    osl = obrot([(B_KOM_RO, OS_Z1), (OS_R, OS_Z1), (OS_R, 0), (OS_R - OS_G, 0),
                 (OS_R - OS_G, OS_Z1 + OS_G), (B_KOM_RO, OS_Z1 + OS_G)])
    osl = osl.cut(az(walec(1.0, OS_Z1 - 1, OS_Z1 + 3, 93.0, 0), OS_AZ))
    dodaj(m, "OSLONA_DNA", bryla(osl), FIOLET,
          opis="Blacha 1 mm pod dnem, 7 mm powietrza; otworek D2 wyrownuje cisnienie i odprowadza skropliny")
    # wizjer: widac lustro przy tulei i wylot rurek, czyli czy poziom opada, a rurki dalej leja
    g0 = B_RO + WZ_L                            # poczatek gwintu, liczony wzdluz osi od plaszcza
    szy = walec_x(WZ_RO, 50.0, g0 + 1, WZ_Z).fuse(walec_x(WZ_GW, g0, g0 + 14, WZ_Z)).cut(
        walec_x(WZ_RI, 40.0, g0 + 15, WZ_Z))
    szy = wizjer(szy).cut(walec(bro, -10, B_H + 50))
    dodaj(m, "WIZJER_KROCIEC", bryla(szy),
          opis="Rura 53x1,5 z gwintem DIN 11851 DN50, przycieta do plaszcza; pochylona o %g st." % WZ_KAT)
    dodaj(m, "WIZJER_USZCZELKA", wizjer(rura_x(WZ_SZ, WZ_RI, g0 + 14, g0 + 16.5, WZ_Z)), CZERW,
          opis="Uszczelka silikonowa lub PTFE")
    dodaj(m, "WIZJER_SZKLO", wizjer(walec_x(WZ_SZ, g0 + 16.5, g0 + 26.5, WZ_Z)), WODA, 60,
          "Szklo borokrzemowe do wizjera DN50; grubosc umowna, wedlug dostawcy")
    dodaj(m, "WIZJER_USZCZELKA_ZEWN", wizjer(rura_x(WZ_SZ, 28.0, g0 + 26.5, g0 + 28, WZ_Z)), CZERW,
          opis="Podkladka pod nakretke")
    nak = walec_x(WZ_NAK, g0 + 5, g0 + 32, WZ_Z).cut(
        [walec_x(WZ_GW, g0, g0 + 28, WZ_Z), walec_x(28.0, g0, g0 + 40, WZ_Z)])
    for i in range(8):
        t = pudlo(g0, g0 + 40, -5, 5, WZ_Z + 42.0, WZ_Z + 60)
        t.rotate(V(0, 0, WZ_Z), V(1, 0, 0), 22.5 + 45 * i)
        nak = nak.cut(t)
    dodaj(m, "WIZJER_NAKRETKA", wizjer(bryla(nak)),
          opis="Nakretka rowkowa DIN 11851 DN50, D92, dokrecana kluczem hakowym")

    z0, zw = B_DEF_Z, B_DEF_Z + B_DEF_W
    defl = obrot([(0, zw), (B_DEF_R, z0), (B_DEF_R, z0 + B_DEF_G),
                  (0, zw + B_DEF_G)])
    dodaj(m, "DEFLEKTOR", defl, MIEDZ,
          opis="Stozek D100: kieruje ciecz do pierscienia, nie do komina")
    nad = obrot([(0, zw), (B_DEF_R, z0), (B_DEF_R, z0 + 34), (0, z0 + 34)])
    wsp = bryla(pudlo(40, 49, -1.5, 1.5, T_GORA - 20, z0 + 20).cut(
        [walec(T_TRO, T_GORA - 40, z0 + 30), nad]))
    for i, a in enumerate((0, 120, 240)):   # poza polem widzenia wizjera
        dodaj(m, "WSPORNIK_%d" % (i + 1), az(wsp, a), MIEDZ,
              opis="Wspornik deflektora na tulei")

    # splyw do kotla: krociec G 1/4 -> zawor -> kolanko -> srubunek -> rurka w kotle
    zs, x1, x2 = B_SPUST_Z, 120.0, 160.0
    dodaj(m, "KROCIEC_G1_4", krociec(bro, G14_R, G14_RI, zs, x1 + 12, 0), MIEDZ,
          opis="Krociec z gwintem zewnetrznym G 1/4 tuz nad dnem bufora")
    zaw = bryla(walec_x(10.5, x1, x2, zs).fuse(
        [walec(5, zs, zs + 20, 140, 0), pudlo(136, 185, -5, 5, zs + 17, zs + 20)]))
    zaw = zaw.cut([walec_x(G14_RI, x1 - 1, x2 + 1, zs), walec_x(G14_R, x1 - 1, x1 + 12, zs),
                   walec_x(G14_R, x2 - 12, x2 + 1, zs)])
    dodaj(m, "ZAWOR_KULOWY_G1_4", zaw, CZERW,
          opis="Zawor kulowy G 1/4, uszczelnienie PTFE; w pracy zamkniety")
    zk = z_splywu() - POZ[m]
    kol = rurka_gieta((K_SPL_X - 22.0, 0.0, zs), [(1.0, 0.0, 0.0), (0.0, 0.0, -1.0)], 22.0,
                      zs - 22.0 - zk, "SPLYW", G14_R, G14_RI)[0]
    pocz = bryla(walec_x(G14_R, x2 - 12, K_SPL_X - 22.0, zs).cut(
        walec_x(G14_RI, x2 - 13, K_SPL_X - 21.0, zs)))
    dodaj(m, "KOLANKO_SPLYWU", bryla(kol.fuse(pocz)), MIEDZ,
          opis="Polaczenie zaworu z kotlem, konce G 1/4")
    dodaj(m, "SRUBUNEK_G1_4", rura(11, G14_R, zk - 12, zk + 12, K_SPL_X, 0), ZOLTY,
          opis="Srubunek: rozlacza splyw przy zdejmowaniu bufora")

# ---------------------------------------------------------------------
# 6. MODULY ZLOZA Z1..Z4
# ---------------------------------------------------------------------
def przytnij(w, r, n=48):
    """Przyciecie wielokata wypuklego do n-kata foremnego o promieniu r."""
    a = r * math.cos(math.pi / n)
    for k in range(n):
        c, d = math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n)
        wyn = []
        for i in range(len(w)):
            p, q = w[i - 1], w[i]
            fp, fq = p[0] * c + p[1] * d - a, q[0] * c + q[1] * d - a
            if fp * fq < 0:
                t = fp / (fp - fq)
                wyn.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
            if fq <= 0:
                wyn.append(q)
        w = wyn
        if not w:
            return w
    return [w[i] for i in range(len(w))
            if math.hypot(w[i][0] - w[i - 1][0], w[i][1] - w[i - 1][1]) > 0.05]


def pole(w):
    return abs(sum(w[i - 1][0] * w[i][1] - w[i][0] * w[i - 1][1]
                   for i in range(len(w)))) / 2


def siatka(rs=SITO_R, rp=PIER_RI):
    """Siatka tkana, uproszczona do plaskiej kratki (bez przeplotu drutow).
    Zwraca (bryla, liczba oczek, pole przeswitu mm2 z odjetym krzyzakiem)."""
    t = SITO_W + SITO_M
    d, n, a = [okrag(rs, OS_O, OS_Z)], int(rp / t) + 1, 0.0
    for i in range(-n, n):
        for j in range(-n, n):
            x, y = (i + 0.5) * t, (j + 0.5) * t
            h = SITO_W / 2
            w = przytnij([(x - h, y - h), (x + h, y - h), (x + h, y + h),
                          (x - h, y + h)], rp)
            if len(w) < 3 or pole(w) < 1.5:
                continue
            a += pole(w)
            k = [V(q[0], q[1], 0) for q in w]
            d.append(Part.makePolygon(k + [k[0]]))
    a -= 2 * (BELKA - SITO_M) * 2 * rp * SITO_W / t       # krzyzak: dwie belki
    return bryla(lico(d).extrude(V(0, 0, SITO_G))), len(d) - 1, a


SITO, SITO_N, SITO_A = siatka()
R_KOM = B_KOM_RO - B_KOM_G                   # promien wewnetrzny komina bufora
SITO_KOM = siatka(R_KOM - 0.3, R_KOM - 1.5)[0]


def sito_stozkowe():
    """Siatka zwinieta w stozek czubkiem w dol. Z=0 to gora pierscienia, na ktorego wewnetrznej krawedzi lezy."""
    r0 = RI - 1.5
    z = lambda r: (r - r0) * SS_TG
    c = SS_CZUB                        # czubek uciety: sito siega 23,5 mm pod czolo modulu
    st = obrot([(c, z(c)), (SS_R, z(SS_R)), (SS_R, z(SS_R) + SS_G), (c, z(c) + SS_G)])
    t = SITO_W + SITO_M
    n, h = int(SS_R / t) + 1, SITO_W / 2
    d = [okrag(SS_R + 1, OS_O, OS_Z)]
    for i in range(-n, n):
        for j in range(-n, n):
            x, y = (i + 0.5) * t, (j + 0.5) * t
            w = przytnij([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], r0 - 0.5)
            if len(w) < 3 or pole(w) < 1.5:
                continue
            k = [V(q[0], q[1], 0) for q in w]
            d.append(Part.makePolygon(k + [k[0]]))
    s = lico(d).extrude(V(0, 0, 80))
    s.translate(V(0, 0, -45))
    return bryla(st.common(s))


SITO_ST = sito_stozkowe()


def pierscien_rozprezny(z1, z2):
    """Pasek 3x1,5 przeciety w jednym miejscu, dociska sie do rury."""
    return bryla(rura(RI, RI - 1.5, z1, z2).cut(pudlo(RI - 3, RI + 1, -1.2, 1.2, z1 - 1, z2 + 1)))


def obrecz_z_zabkami(zr, n=30):
    """Obrecz 3 mm przy scianie, pod nia zabki 3,5 mm odgiete do srodka. Zwraca (obrecz, ten sam ksztalt bez wciec)."""
    pelny = obrot([(RI, zr), (RI, zr + 3.0), (RI, zr + 6.03), (RI - 0.5, zr + 6.03), (RI - 0.5, zr + 3.165),
                   (RI - 2.183, zr + 0.25), (RI - 1.75, zr)][1:])
    naciecia = []
    for i in range(n):
        w = Part.Face(Part.makePolygon([V(24, 0, zr + 2.6), V(24, 3.3, zr - 0.3), V(24, -3.3, zr - 0.3),
                                        V(24, 0, zr + 2.6)])).extrude(V(6.2, 0, 0))
        w.rotate(V(0, 0, 0), V(0, 0, 1), 360.0 / n * (i + 0.5))
        naciecia.append(w)
    return bryla(pelny.cut(naciecia)), pelny


def pierscien_z_krzyzakiem(z1, z2, r=PIER_RO, rp=PIER_RI):
    """Pierscien wkladki z dwiema skrzyzowanymi belkami, jedna bryla."""
    p = obrot([(rp, z1), (r, z1), (r, z2), (rp, z2)])
    k = walec((rp + r) / 2, z1 - 1, z2 + 1)
    b = [pudlo(-r, r, -BELKA / 2, BELKA / 2, z1, z2).common(k),
         pudlo(-BELKA / 2, BELKA / 2, -r, r, z1, z2).common(k)]
    return bryla(p.fuse(b))


def zaczep(r, z1, z2, kat):
    """Maly klocek przyspawany do scianki rury; wkladka lezy na jego gorze."""
    return az(pudlo(r - ZACZ_L, r + 1, -ZACZ_B / 2, ZACZ_B / 2, z1, z2).common(
        walec(r, z1 - 1, z2 + 1)), kat)


def wyciecia(r, z1, z2):
    """Trzy naciecia wkladki bagnetowej: przechodza obok zaczepow."""
    return [az(pudlo(r - ZACZ_L - 0.4, r + 2, -ZACZ_B / 2 - 1, ZACZ_B / 2 + 1, z1, z2), a)
            for a in (0, 120, 240)]


def rowki(r, z1, z2):
    """Trzy rowki od spodu wkladki: opada nimi na zaczepy i bez uniesienia nie da sie jej obrocic."""
    return [az(pudlo(r - ZACZ_L - 0.4, r + 2, -ZACZ_B / 2 - 0.5, ZACZ_B / 2 + 0.5, z1, z2), a)
            for a in (60, 180, 300)]


def stozek_flegmy():
    """Stozek z blachy 1 mm z 6 zabkami: ciecz splywa krawedziami na czubki.
    Zabki nie sa zaginane, leza w plaszczyznie stozka i sa jego najnizszym punktem."""
    r = CENTR_R1 - 1.0
    z = 3.8 - (RI - r) * CENTR_TG
    st = obrot([(RI, 4.8), (r, z + 1), (r, z), (RI, 3.8)])
    p = []
    for k in range(2 * CENTR_N):
        q, a = (CENTR_R2 if k % 2 else CENTR_R1), math.pi * k / CENTR_N
        p.append(V(q * math.cos(a), q * math.sin(a), -10))
    return bryla(st.cut(lico([Part.makePolygon(p + [p[0]])]).extrude(V(0, 0, 25))))


def buduj_zloze(m):
    L = L_Z[m]
    r = obrot([(RI, 0)] + kolnierz(RO, RF, 0, 1) + kolnierz(RO, RF, L, -1)[::-1]
              + [(RI, L)])
    zlacze(m, RO, RI, RF, "2,5 cala")
    if m == "Z1":
        r = r.cut(przebicie(T_RI, RI, RO, Z1_SONDA, 0))
    dodaj(m, "RURA", r, przezr=60, opis="Rura 63,5x1,5 z kolnierzami clamp 2,5 cala, L=%g" % L)
    g, p = SITO_G, PIER_G
    zd, zg = STREFA - g, L - STREFA + g          # gora pierscienia dolnego, dol pierscienia gornego
    wklesle = KOLEJ[KOLEJ.index(m) + 1:][:1] and KOLEJ[KOLEJ.index(m) + 1] in L_Z   # nad nim jest kolejne zloze
    dodaj(m, "PIERSCIEN_DOLNY", pierscien_rozprezny(zd - p, zd), MIEDZ,
          opis="Pasek 3x1,5, dlugosc 183, zwiniety na D61,5; ma dolegac do rury (szczelina do 0,10)")
    s = SITO_ST.copy()
    s.translate(V(0, 0, zd))
    dodaj(m, "SITO_STOZKOWE_DOLNE", s, FIOLET,
          opis="Siatka 304 oczko %g, drut %g, stozek %g st. czubkiem w dol; nosi zloze i kieruje ciecz na srodek"
          % (SITO_W, SITO_M, SS_KAT))
    for n, a in enumerate((60, 180, 300)):
        dodaj(m, "ZACZEP_%d" % (n + 1), zaczep(RI, 3.0, zd - p, a), ZOLTY,
              opis="Zaczep przyspawany do rury, opiera pierscien sita")
    dodaj(m, "PIERSCIEN_GORNY", pierscien_rozprezny(zg, zg + p),
          MIEDZ, opis="Pasek 3x1,5, dlugosc 183, zwiniety na D61,5; trzyma gorne sito")
    if wklesle:
        s = SITO_ST.copy()
        s.translate(V(0, 0, zg + p))
        dodaj(m, "SITO_STOZKOWE_GORNE", s, FIOLET,
              opis="Takie samo sito, rownolegle pod sitem modulu wyzej")
    else:
        s = SITO.copy()
        s.translate(V(0, 0, L - STREFA))
        dodaj(m, "SITO_GORNE", s, FIOLET, opis="Plaska siatka przeciw porywaniu; %g mm wolnego pod nia" % WOLNE)
    if m == "Z1":
        port_termometru(m, "T10", RO, Z1_SONDA, 0, 50.0, "10 polka")
    luzne = []
    for n, zr in enumerate(PIER_ZL[m] if PIER_TYP != "BRAK" else ()):         # przeciecia na przemian po obu stronach
        if PIER_TYP == "ZABKI":
            q, pelny = obrecz_z_zabkami(zr)
            gr, wys, op = 2.3, 6.03, "blacha 0,5, pasek 186x6,5, 30 zabkow odgietych do srodka 60 st. od poziomu"
        elif PIER_TYP == "DRUT":
            q = Part.makeTorus(RI - PIER_DRUT / 2, PIER_DRUT / 2, V(0, 0, zr + PIER_DRUT / 2))
            gr, wys, op = PIER_DRUT, PIER_DRUT, "drut sprezynowy 1.4310 fi 2, dlugosc 182"
        else:
            q = rura(RI, RI - 1.5, zr, zr + PIER_G)
            gr, wys, op = 1.5, PIER_G, "pasek 3x1,5, dlugosc 183"
        if PIER_TYP != "ZABKI":
            pelny = None
        x = (RI - gr - 1, RI + 1) if n % 2 else (-RI - 1, -RI + gr + 1)
        pp = PIER_PRZER[PIER_TYP] / 2
        q = bryla(q.cut(pudlo(x[0], x[1], -pp, pp, zr - 1, zr + wys + 1)))
        # styk drutu z rura jest linia: ze zloza wycinamy prosty pierscien wokol drutu
        luzne.append({"PASEK": q, "ZABKI": pelny, "DRUT": rura(RI, RI - gr, zr, zr + wys)}[PIER_TYP])
        dodaj(m, "PIERSCIEN_SCIENNY_%d" % (n + 1), q, MIEDZ,
              opis="Pierscien rozprezny bez siatki: %s, zwiniety na D61,5; ma dolegac do rury, Z=%g" % (op, zr))
    if POKAZ_ZLOZE:
        r0, u = RI - 1.5, zd + SS_G
        zb = u + (SS_R - r0) * SS_TG                  # nad brzegiem sita
        dol = [(0, u - r0 * SS_TG), (SS_R, zb), (RI, zb)]
        gora = ([(RI, zg), (r0, zg), (r0, zg + p - 0.1), (0, zg + p - 0.1 - r0 * SS_TG)] if wklesle
                else [(RI, L - STREFA - WOLNE), (0, L - STREFA - WOLNE)])
        z = obrot(dol + gora)
        z = z.cut(luzne) if luzne else z
        if m == "Z1":
            z = z.cut(walec_x(T_SONDA_R, -5, 40, Z1_SONDA))
        dodaj(m, "HENITOM_UMOWNY", z, ZLOZE, 75,
              "Umowna objetosc czynna Henitom 3,8 mm, H=%g" % (L - 2 * STREFA))


def odbior_serca(m, x, z):
    """Zlaczka, rurka 8x1 stale w dol i zaworek na jej koncu, za chlodnica."""
    dodaj(m, "ZLACZKA_ODBIORU", az(rura_x(9, 4, x, x + 12, z).fuse(
        rura_x(9, O_ODB_R, x - 12, x, z)), 180), ZOLTY, opis="Zlaczka G 1/4 na rurke 8 mm")
    rk = rurka_gieta((x + 12, 0.0, z), [(1.0, 0.0, 0.0), (0.0, 0.0, -1.0)], 20.0, ODB_SPAD,
                     "ODBIOR_SERCA", 4.0, 3.0)[0]
    dodaj(m, "RURKA_DO_CHLODNICY", az(rk, 180), ZIEL,
          opis="Rurka 8x1, caly czas w dol; chlodnicy (1 m rurki w zimnej wodzie) nie narysowano")
    zw = zawor_igl().copy()
    zw.rotate(OS_O, V(0, 1, 0), 90.0)
    dodaj(m, "ZAWOR_ODBIORU", az(przesun(zw, x + 32, 0, z - 20 - ODB_SPAD), 180), CZERW,
          opis="Zaworek precyzyjny (iglowy) G 1/4 ZA chlodnica, na zimnej cieczy")


# ---------------------------------------------------------------------
# 7. OLM PELNY (H114,5, OD104): polka z kominem, odbior boczny tuz nad polka
# ---------------------------------------------------------------------
def buduj_olm():
    m = "OLM"
    ri, h = O_RO - O_G, O_H
    sz = SZYJKA
    zlacze(m, RO, RI, RF, "2,5 cala")
    k = obrot([(RI, 0)] + kolnierz(RO, RF, 0, 1)
              + [(RO, sz + 2 - BL), (O_RO, sz + 2 - BL), (O_RO, h - sz - 2), (ri, h - sz - 2),
                 (ri, sz + 2), (RI, sz + 2)]).cut(
        [przebicie(O_ODB_RI, ri, O_RO, O_ODB_Z, 180), przebicie(T_RI, ri, O_RO, O_T_Z, 90)])
    dodaj(m, "KORPUS", k, przezr=60, opis="Rura 104x2 z dnem i dolnym clampem")
    dodaj(m, "POKRYWA_Z_OKAPNIKIEM",
          obrot([(RI, h - sz - 4), (RO, h - sz - 4), (RO, h - sz - 2),
                 (O_RO, h - sz - 2), (O_RO, h - sz - 2 + BL), (RO, h - sz - 2 + BL)]
                + kolnierz(RO, RF, h, -1)[::-1] + [(RI, h)]), przezr=30,
          opis="Okapnik kieruje ciecz ze sciany na daszek")
    zp = O_POLKA
    dodaj(m, "POLKA_ZBIORCZA",
          rura(ri, RO, zp - BL, zp).cut(walec(6, zp - 5, zp + 5, O_SPLYW_R, 0)), MIEDZ,
          opis="Pelne zebranie cieczy z wyzszego zloza")
    dodaj(m, "KOMIN_PARY", rura(RO, RI, zp - BL, O_KOM_Z), MIEDZ,
          opis="Niezalezna droga pary przez polke")
    a, b, r = O_DASZEK_Z, O_DASZEK_Z + O_DASZEK_W, O_DASZEK_R
    dodaj(m, "DASZEK", obrot([(0, b), (r, a), (r, a + 1.5), (0, b + 1.5)]), MIEDZ,
          opis="Daszek: ciecz trafia na polke, nie do komina")
    nad = obrot([(0, b), (r, a), (r, a + 12), (0, a + 12)])
    w = bryla(pudlo(30, 36, -1, 1, zp + 2, a + 6).cut([walec(RO, zp, a + 10), nad]))
    for i, kat in enumerate((60, 180, 300)):
        dodaj(m, "WSPORNIK_DASZKA_%d" % (i + 1), az(w, kat), MIEDZ,
              opis="Wspornik daszka")
    r, z, hm = O_MISA_R, O_MISA_Z, O_MISA_H
    dodaj(m, "RURA_PRZELEWOWA", rura(6, 5, z + 3, O_PRZELEW, O_SPLYW_R, 0), WODA,
          opis="Przelew ID10; dolny koniec zanurzony w misie (zamkniecie cieczowe)")
    pkt = punkty3(60)
    mis = bryla(walec(r, z, z + hm).fuse(pudlo(15, ri + 1, -7.5, 7.5, z, z + hm)))
    wn = bryla(walec(r - 1.5, z + 1.5, z + 12).fuse(
        pudlo(15, 47.5, -6.5, 6.5, z + 1.5, z + 12)))
    mis = bryla(mis.common(walec(ri, z - 5, z + 15)).cut(wn)).cut(
        [walec(DYSZA_D / 2, z - 1, z + 3, x, y) for x, y in pkt])
    dodaj(m, "MISA_POWROTU_3", mis, WODA,
          opis="Powrot flegmy w 3 punktach na r17,5, dysze D2,8")
    w = bryla(pudlo(r - 2, ri + 1, -1, 1, z, z + 5).cut(walec(r, z - 5, z + 15))
              .common(walec(ri, z - 5, z + 15)))
    dodaj(m, "WSPORNIK_MISY", az(w, 180), opis="Drugi punkt podparcia misy")
    for i, (x, y) in enumerate(pkt):
        dodaj(m, "RURKA_POWROTU_%d" % (i + 1), rura(3, 2, 2, z, x, y), WODA,
              opis="Punkt powrotu %d/3 na nizsze zloze" % (i + 1))
    port_termometru(m, "TOLM", O_RO, O_T_Z, 90, 50.0, "para na wysokosci OLM")
    dodaj(m, "ODBIOR_G1_4", krociec(O_RO, O_ODB_R, O_ODB_RI, O_ODB_Z, 85, 180), ZIEL,
          opis="Odbior serca, gwint zewnetrzny G 1/4; oproznia jeziorko do polki")
    odbior_serca(m, 85.0, O_ODB_Z)


# ---------------------------------------------------------------------
# 7a. OLM PROSTY (H80) na rurze 63,5: dno z kominem 40x1, 3 otwory przelewu, daszek
# ---------------------------------------------------------------------
def buduj_olm_prosty():
    m, h, ko, ki = "OLM", OP_H, OP_KOM_R, OP_KOM_R - OP_KOM_G
    zlacze(m, RO, RI, RF, "2,5 cala")
    k = obrot([(RI, 0)] + kolnierz(RO, RF, 0, 1) + kolnierz(RO, RF, h, -1)[::-1] + [(RI, h)])
    dodaj(m, "RURA", k.cut([przebicie(O_ODB_RI, RI, RO, OP_ODB_Z, 180), przebicie(T_RI, RI, RO, OP_T_Z, 90)]),
          przezr=60, opis="Rura 63,5x1,5 z krocami clamp 2,5 cala, L=%g" % h)
    dodaj(m, "DNO", rura(RI, ko, OP_DNO - BL, OP_DNO), MIEDZ,
          opis="Krazek D60,5/40 x 1,5; wierzch na Z=%g jest dnem jeziorka" % OP_DNO)
    zp = OP_DNO + OP_JEZ                          # dolna krawedz otworow = poziom przelewu
    zeby = []
    for i in range(6):                          # zabki u dolu komina: ciecz kapie z 6 czubkow
        w = Part.Face(Part.makePolygon([V(ko - 4, -9.8, OP_KOM_Z0 - 0.1), V(ko - 4, 9.8, OP_KOM_Z0 - 0.1),
                                        V(ko - 4, 0, OP_KOM_Z0 + OP_ZEB), V(ko - 4, -9.8, OP_KOM_Z0 - 0.1)]))
        zeby.append(az(w.extrude(V(6, 0, 0)), 60 * i))
    kom = rura(ko, ki, OP_KOM_Z0, OP_KOM_Z).cut(
        [az(walec_x(OP_OTW_R, ki - 6, ko + 6, zp + OP_OTW_R), a) for a in (30, 150, 270)] + zeby)
    dodaj(m, "KOMIN_PARY", kom, MIEDZ,
          opis="Rura 40x1, L=%g; 3 otwory D6 na przelew, dolna krawedz Z=%g; u dolu 6 zabkow"
          % (OP_KOM_Z - OP_KOM_Z0, zp))
    a, b, r = OP_DASZEK_Z, OP_DASZEK_Z + OP_DASZEK_W, OP_DASZEK_R
    dodaj(m, "DASZEK", obrot([(0, b), (r, a), (r, a + 1.5), (0, b + 1.5)]), MIEDZ,
          opis="Daszek D46: ciecz trafia do jeziorka, nie do komina")
    nad = obrot([(0, b), (r, a), (r, a + 12), (0, a + 12)])
    w = bryla(pudlo(ko - 3, r - 0.5, -1, 1, OP_KOM_Z - 6, a + 6).cut([walec(ko, OP_DNO, a + 10), nad]))
    for i, kat in enumerate((0, 120, 240)):
        dodaj(m, "WSPORNIK_DASZKA_%d" % (i + 1), az(w, kat), MIEDZ, opis="Wspornik daszka 3x2")
    port_termometru(m, "TOLM", RO, OP_T_Z, 90, 50.0, "para na wysokosci OLM")
    dodaj(m, "ODBIOR_G1_4", krociec(RO, O_ODB_R, O_ODB_RI, OP_ODB_Z, 60, 180), ZIEL,
          opis="Odbior serca, gwint zewnetrzny G 1/4; otwor D6 jest caly pod lustrem")
    odbior_serca(m, 60.0, OP_ODB_Z)


# ---------------------------------------------------------------------
# 8. GLOWICA (rura 204x2): 6 elementow do wspawania, bez przegrod
#    para: komin -> pod daszkiem na boki -> w gore miedzy zwoje
#    ciecz: jeziorko na dnie -> 3 otwory w kominie -> sciana -> stozek nad Z4
# ---------------------------------------------------------------------
def buduj_glowice():
    m = "GLOWICA"
    gro = RO2
    zlacze(m, RO, RI, RF, "2,5 cala")
    z_tg, y_lm = G_KOM_Z + 7.5, 85.0

    # skraplacz: jedna ciagla rura karbowana, oba konce przez pokrywe
    os_r, osie = os_skraplacza()
    sk, os_ks, dl = rura_karbowana(os_r, G_H + 30.0)
    o = dodaj(m, "SKRAPLACZ_KARBOWANY_DN12", sk, WODA,
              opis="Rura karbowana DN12 (D16/12), 2 x %g zwoju, jeden kawalek %.1f m"
              % (W_N, dl / 1000))
    os_ks.translate(V(0, 0, POZ[m]))
    OSIE_RUR[o.Name] = (os_ks, W_RO)
    if App.GuiUp:
        o.ViewObject.DisplayMode = "Shaded"    # bez krawedzi: karbow jest prawie 3000 polowek
    KORZEN.addProperty("App::PropertyString", "Rura_karbowana", "K63", "")
    KORZEN.Rura_karbowana = "%.2f m w kolumnie; kupic %.0f m" % (
        dl / 1000, math.ceil(dl / 1000 + 0.6))
    wyjscia = [walec(W_RO, G_POKR - 5, G_H + 5, x, y) for x, y in osie]
    for i, (x, y) in enumerate(osie):
        dlawik(m, ("WODA_WYLOT", "WODA_WLOT")[i], x, y, G_H,
               ("Wylot cieplej wody (zwoje zewnetrzne)", "Wlot zimnej wody (zwoje wewnetrzne)")[i])

    cz = G_POKR - GU                            # czolo clampu 8 cali
    korpus = obrot([(RI, 0)] + kolnierz(RO, RF, 0, 1)
                   + [(RO, G_DNO - BL), (RO2, G_DNO - BL)] + kolnierz(RO2, RF2, cz, -1)[::-1]
                   + [(RI2, cz), (RI2, G_DNO), (RI, G_DNO)])
    korpus = korpus.cut([walec(G14_RI, 10, 25, 0, y_lm), przebicie(T_RI, G_R, gro, z_tg, 180)])
    dodaj(m, "KORPUS", korpus, przezr=65, opis="Rura 204x2 z dnem; na dnie jeziorko")
    pokr = rura(RI2, 9, G_H - BL, G_H)
    dodaj(m, "KROCIEC_POKRYWY_CLAMP_8",
          obrot([(RI2, G_POKR)] + kolnierz(RO2, RF2, G_POKR, 1) + [(RO2, G_H), (RI2, G_H)]),
          opis="Krociec clamp 8 cali uciety na 6 mm, w nim krazek pokrywy")
    xv, yv = (TV_R * math.cos(math.radians(TV_AZ)), TV_R * math.sin(math.radians(TV_AZ)))
    dodaj(m, "POKRYWA", pokr.cut(wyjscia + [walec(T_RI, G_POKR - 5, G_H + 5, xv, yv)]),
          przezr=60,
          opis="Krazek D200x1,5 w krocu 8 cali, wyjmowany razem ze skraplaczem")
    dodaj(m, "ODPOWIETRZENIE_OTWARTE", rura(10.5, 9, G_H, W_WYLOT), CZERW,
          opis="ID18 na srodku pokrywy, STALE OTWARTE, BEZ ZAWORU. Wyprowadzic na zewnatrz")
    for n, b, k, op in (("USZCZELKA_POKRYWY", uszczelka(RI2, RF2), GUMA, "Uszczelka silikonowa"),
                        ("OBEJMA_POKRYWY", az(obejma(RO2, RF2), 60), ZOLTY, "Obejma clamp")):
        dodaj(m, n, przesun(b, 0, 0, G_POKR), k, opis=op + " 8 cali")

    # komin z trzema otworami przelewu
    dodaj(m, "KOMIN_PARY", rura(RO, RI, G_DNO, G_KOM_Z).cut(
        [az(walec_x(4, 20, 40, G_PRZELEW + 4), a) for a in (30, 150, 270)]), MIEDZ,
        opis="Komin pary; 3 otwory D8, kazdy miedzy dwoma zabkami stozka")
    dodaj(m, "STOZEK_REFLUKSU", stozek_flegmy(), MIEDZ,
          opis="Stozek z zabkami: centruje flegme nad Z4")
    a, b, r = G_DASZEK_Z, G_DASZEK_Z + G_DASZEK_W, G_DASZEK_R
    dodaj(m, "DASZEK", obrot([(0, b), (r, a), (r, a + 1.5), (0, b + 1.5)]), MIEDZ,
          opis="Skropliny spadaja do jeziorka, nie do komina")
    nad = obrot([(0, b), (r, a), (r, a + 12), (0, a + 12)])
    w = bryla(pudlo(30, 36, -1, 1, G_DNO + 14, a + 6).cut([walec(RO, 10, a + 10), nad]))
    for i, kat in enumerate((90, 210, 330)):
        dodaj(m, "WSPORNIK_DASZKA_%d" % (i + 1), az(w, kat), MIEDZ,
              opis="Wspornik daszka na kominie")

    # puszka dnem do gory na 3 nozkach stojacych na daszku
    pu = rura(PU_RO, PU_RO - PU_G, PU_Z1, PU_Z2 + BL).cut(walec(PU_RO - PU_G, PU_Z1 - 1, PU_Z2))
    pu = bryla(pu.fuse(walec(PU_RO, PU_Z2, PU_Z2 + BL))).cut(walec(1.5, PU_Z2 - 1, PU_Z2 + BL + 1, 30, 0))
    dodaj(m, "PUSZKA", pu, STAL, 50,
          "Rura 88,9x2, L=%g, gora zamknieta krazkiem 1,5 z otworem D3; zamyka srodek zwojow" % (PU_Z2 - PU_Z1))
    dach = obrot([(0, 0), (60, 0), (60, a - 18 * G_DASZEK_W / r + 1.5), (0, b + 1.5)])
    nz = bryla(pudlo(36, PU_RO - PU_G + 0.6, -5, 5, a, PU_Z1 + 14).cut(
        [dach, rura(PU_RO + 5, PU_RO - PU_G, PU_Z1 - 30, PU_Z2)]))
    nz = bryla(nz.cut(pudlo(30, 40.4, -6, 6, PU_Z1 - 1, PU_Z1 + 20)))
    for i, kat in enumerate((30, 150, 270)):
        dodaj(m, "NOZKA_PUSZKI_%d" % (i + 1), az(nz, kat), MIEDZ,
              opis="Nozka puszki z blachy 2 mm, przyspawana do daszka i puszki")

    dodaj(m, "ODBIOR_LM_G1_4", rura(G14_R, G14_RI, SZYJKA - 22, SZYJKA, 0, y_lm), ZIEL,
          opis="Odbior przedgonu z dna w dol, gwint zewnetrzny G 1/4 pod zawor")
    zl = zawor_kul().copy()
    zl.rotate(OS_O, V(0, 1, 0), 90.0)           # os X -> -Z, dzwignia na zewnatrz
    dodaj(m, "ZAWOR_PRZEDGONU", az(przesun(zl, y_lm, 0, SZYJKA - 10), 90), CZERW,
          opis="Zawor kulowy G 1/4, uszczelnienie PTFE; przedgon porcjami po ok. 25 ml")
    port_w_pokrywie(m, "TV", xv, yv, G_H, TV_L,
                    "temperatura gazu tuz przed odpowietrzeniem; wzrost = para ucieka")
    port_termometru(m, "TG", gro, z_tg, 180, 100.0, "para w glowicy, pod daszkiem")


# ---------------------------------------------------------------------
# 8a. MOCOWANIE DO SCIANY z regulacja pionu
#     lewo-prawo: dwie sruby M8 w ramionach przesuwaja kostke z pretem M16
#     przod-tyl:  dwie nakretki M16 po obu stronach plyty czolowej
#     ciezar kolumny niesie kociol; obejma tylko prowadzi i pozwala na poslizg
# ---------------------------------------------------------------------
def walec_y(r, y1, y2, x=0.0):
    return Part.makeCylinder(r, y2 - y1, V(x, y1, 0), V(0, 1, 0))


def nakretka_y(sw, ri, y1, y2):
    """Nakretka szesciokatna o osi Y, sw = rozmiar klucza."""
    r = sw / math.sqrt(3)
    p = [V(r * math.cos(math.pi * k / 3), y1, r * math.sin(math.pi * k / 3))
         for k in range(6)]
    n = Part.Face(Part.makePolygon(p + [p[0]])).extrude(V(0, y2 - y1, 0))
    return bryla(n).cut(walec_y(ri, y1 - 1, y2 + 1))


def uchwyt_scienny(nr, zc):
    m, ws, zk = "MOCOWANIE", U_SCIANA, U_ZAKRES
    yp, yk = -89.0, -95.0                     # plyta czolowa: przod, tyl
    ykk = yk - 30.0                           # tyl kostki
    ysr = yk - 15.0                           # os srub bocznych

    def d(nazwa, ksztalt, kolor, opis):
        dodaj(m, "U%d_%s" % (nr, nazwa), przesun(ksztalt, 0, 0, zc), kolor, opis=opis)

    # rama spawana: plyta scienna, dwa plaskowniki 40x8, plyta czolowa, 2 nakretki M8
    rama = pudlo(-90, 90, -ws, -ws + 6, -60, 60).fuse(
        [pudlo(52, 60, -ws + 6, yk, -20, 20), pudlo(-60, -52, -ws + 6, yk, -20, 20),
         pudlo(-60, 60, yk, yp, -30, 30)])
    for x1, x2 in ((60, 67), (-67, -60)):
        n = Part.makeCylinder(7.5, x2 - x1, V(x1, ysr, 0), V(1, 0, 0))
        rama = rama.fuse(n)
    rama = bryla(rama.removeSplitter())
    szcz = pudlo(-zk, zk, yk - 1, yp + 1, -8.5, 8.5).fuse(
        [walec_y(8.5, yk - 1, yp + 1, -zk), walec_y(8.5, yk - 1, yp + 1, zk)])
    otw = [Part.makeCylinder(4, 160, V(-80, ysr, 0), V(1, 0, 0)), szcz]
    kotwy = [(x, z) for x in (-75, 75) for z in (-45, 45)]
    for x, z in kotwy:
        otw.append(przesun(walec_y(4.5, -ws - 1, -ws + 7, x), 0, 0, z))
    d("RAMA_SPAWANA", rama.cut(otw), STAL,
      "Plyta 180x120x6, plaskowniki 40x8, plyta czolowa ze szczelina na pret M16")
    for i, (x, z) in enumerate(kotwy):
        k = walec_y(4, -ws - 55, -ws + 6, x).fuse(walec_y(6.5, -ws + 6, -ws + 12, x))
        d("KOTWA_%d" % (i + 1), przesun(k, 0, 0, z), GUMA,
          "Kotwa M8 dobrana do rodzaju sciany")

    # kostka i nakretki: skrecaja pret z plyta czolowa
    d("KOSTKA", pudlo(-17, 17, ykk, yk, -17, 17).cut(walec_y(8.2, ykk - 1, yk + 1)), MIEDZ,
      "Kostka 34x30x34 na precie; o nia opieraja sie sruby boczne")
    d("NAKRETKA_PRZEDNIA_M16", nakretka_y(24, 8, yp, yp + 13), ZOLTY,
      "Odsuwa lub blokuje: 1 obrot = 2 mm")
    d("NAKRETKA_TYLNA_M16", nakretka_y(24, 8, ykk - 13, ykk), ZOLTY,
      "Dociaga lub blokuje: 1 obrot = 2 mm")
    for n, k in (("PRAWA", 0), ("LEWA", 180)):
        # lustrzane polozenie: obrot wokol osi pionowej przez srodek kostki
        def lus(s):
            s = s.copy()
            s.rotate(V(0, ysr, 0), OS_Z, k)
            return s
        sr = Part.makeCylinder(4, 75, V(17, ysr, 0), V(1, 0, 0)).fuse(
            Part.makeCylinder(13, 14, V(84, ysr, 0), V(1, 0, 0)))
        prz = Part.makeCylinder(7.5, 6, V(68, ysr, 0), V(1, 0, 0)).cut(
            Part.makeCylinder(4, 8, V(67, ysr, 0), V(1, 0, 0)))
        d("SRUBA_BOCZNA_" + n, lus(sr), CZERW,
          "Sruba M8 z pokretlem, lewo-prawo: 1 obrot = 1,25 mm")
        d("PRZECIWNAKRETKA_" + n, lus(prz), ZOLTY, "Blokada sruby bocznej M8")

    # obejma dwudzielna na rurze, wykladzina 2 mm
    r1, r2 = RO + 2.0, RO + 6.0
    def pol(ri, ro, y1, y2):
        return bryla(rura(ro, ri, -20, 20).common(pudlo(-80, 80, y1, y2, -21, 21)))
    otwo = [walec_y(4.2, -20, 20, x) for x in (-52, 52)]
    tyl = pol(r1, r2, -80, -2).fuse([pudlo(r2 - 1.5, 62, -8, -2, -20, 20),
                                    pudlo(-62, -r2 + 1.5, -8, -2, -20, 20),
                                    walec_y(8, ykk - 40, -r1 - 1)])
    d("OBEJMA_TYL_Z_PRETEM_M16", bryla(tyl).cut(otwo + [walec(r1, -21, 21)]), ZIEL,
      "Polowka obejmy z przyspawanym pretem M16, klasa min. 5.6 lub A2-70")
    prz = pol(r1, r2, 2, 80).fuse([pudlo(r2 - 1.5, 62, 2, 8, -20, 20),
                                  pudlo(-62, -r2 + 1.5, 2, 8, -20, 20)])
    d("OBEJMA_PRZOD", bryla(prz).cut(otwo + [walec(r1, -21, 21)]), ZIEL,
      "Zdejmowana polowka obejmy: kolumne wklada sie od przodu")
    for n, y1, y2 in (("TYL", -80, -2), ("PRZOD", 2, 80)):
        d("WYKLADZINA_" + n, pol(RO, r1, y1, y2), GUMA,
          "PTFE 2 mm: rura moze sie slizgac przy nagrzewaniu")
    for i, x in enumerate((-52, 52)):
        sr = walec_y(4, -16, 14, x).fuse([walec_y(6.5, 8, 14, x), walec_y(6.5, -15, -8, x)])
        d("SRUBA_OBEJMY_%d" % (i + 1), sr, ZOLTY, "Sruba M8 z nakretka")


# ---------------------------------------------------------------------
# 9. BUDOWA
# ---------------------------------------------------------------------
buduj_kociol()
buduj_bufor()
for _m in KOLEJ:
    if _m == "OLM":
        buduj_olm_prosty() if OLM_PROSTY else buduj_olm()
    else:
        buduj_zloze(_m)
buduj_glowice()
for _i, _z in enumerate(U_POZIOMY):
    uchwyt_scienny(_i + 1, _z)

# parametry kontrolne widoczne w drzewie
_v_kot = K_V / 1e6
_h_c = B_LUSTRO - B_DNO
_v_buf = B_A_CIECZ * _h_c / 1e6
_a_buf = 2 * math.pi * B_KOM_RO * _h_c / 1e6      # grzeje tylko sciana komina
_z_pal = POZ["BUFOR"] + B_DNO - 2                       # spod grzanego dna
_z_max = (K_STOPA + K_SPOD + K_NAPELN * 1e6 / (math.pi * KR ** 2)
          - K_SPAD / 3)
_h_zl = sum(L_Z.values()) - 2 * STREFA * len(L_Z)
_l_w = sum(math.hypot(2 * math.pi * r, W_SKOK) * W_N for r in W_R)
_a_w = W_M2 * _l_w / 1000
_przes = 100.0 * SITO_A / (math.pi * RI ** 2)
# rury korpusow miedzy dnem i pokrywa o srednicy zewnetrznej rury (spoina czolowa)
_l_olm = WYS["OLM"] - 2 * (SZYJKA + O_G)
for _n, _w in (("Modul_OLM", OLM_TYP),
               ("Ciecie_rura_104x2", "nie ma" if OLM_PROSTY
                else "%.1f mm miedzy dnem a pokrywa D104" % _l_olm),
               ("Ciecie_rura_204x2", "%.1f mm minus wysokosc krocca clamp 8 cali"
                % (G_POKR - GU - G_DNO)),
               ("Wsad", "%.0f-%.0f l; w kotle zawsze min. %.0f l"
                % (K_WSAD_MIN, K_NAPELN, K_MIN)),
               ("Wysokosc", "%.1f mm (limit %.0f)" % (H_CALK, H_LIMIT)),
               ("Kociol_brutto", "%.3f l" % _v_kot),
               ("Bufor_do_krawedzi", "%.3f l" % _v_buf),
               ("Zloze_czynne", "%.0f mm" % _h_zl),
               ("Skraplacz_zwoje", "%.2f m DN12; %.3f m2" % (_l_w / 1000, _a_w)),
               ("Przeswit_sita", "%d oczek; %.0f %% przekroju rury"
                % (SITO_N, _przes)),
               # U=250..550 W/m2K to zalozenie obliczeniowe, nie pomiar
               ("Grzanie_bufora", "%.4f m2; przy dT=8 K: %.0f W (%.0f..%.0f W)"
                % (_a_buf, 3200 * _a_buf, 2000 * _a_buf, 4400 * _a_buf)),
               ("Zloze_w_kominie", "%.0f mm sprezynek, D%.0f" % (B_ZL_H, 2 * R_KOM)),
               ("Czujnik_TV", "%.0f mm od osi, koniec sondy %.0f mm pod pokrywa"
                % (TV_R, TV_L - (G_H - G_POKR) - T_L - 5)),
               # czas ogrzania calej wody w zwojach od wylotu do 78 st.; para moze uciec wczesniej
               ("Zapas_po_zaniku_wody", "szacunek, nie zabezpieczenie: ok. %.0f s przy %.0f W i wylocie %.0f st."
                % (math.pi * W_RI ** 2 * _l_w / 1e6 * 4182 * (78 - C_WYLOT) / C_MOC,
                   C_MOC, C_WYLOT)),
               ("Woda_chlodzaca", "%.0f->%.0f st.: %.2f l/min; obieg %.0f->%.0f st.: %.1f l/min"
                % (C_ZIMNA, C_WYLOT, C_MOC * 60 / 4182 / (C_WYLOT - C_ZIMNA),
                   C_OBIEG, C_WYLOT, C_MOC * 60 / 4182 / (C_WYLOT - C_OBIEG))),
               ("Uchwyt", "Z=%.0f; sciana %.0f mm od osi; +/-%.0f mm"
                % (U_POZIOMY[0], U_SCIANA, U_ZAKRES)),
               ("Lustro_kotla", "%.0f l: Z=%.0f; dno bufora Z=%.0f"
                % (K_NAPELN, _z_max, _z_pal))):
    KORZEN.addProperty("App::PropertyString", _n, "K63", "")
    setattr(KORZEN, _n, _w)
    App.Console.PrintMessage("K63 %s: %s\n" % (_n, _w))


# ---------------------------------------------------------------------
# 10. OPCJONALNA KONTROLA KOLIZJI (KONTROLA=True)
# ---------------------------------------------------------------------
def kontrola_kolizji(tol=0.5):
    """Lista par o wspolnej objetosci > tol mm3; styk powierzchni jest dozwolony."""
    wynik = []
    bb = [(o, o.Shape, o.Shape.BoundBox) for o in CZESCI]
    for i in range(len(bb)):
        a = bb[i][2]
        for j in range(i + 1, len(bb)):
            b = bb[j][2]
            if (min(a.XMax, b.XMax) - max(a.XMin, b.XMin) < 0.01
                    or min(a.YMax, b.YMax) - max(a.YMin, b.YMin) < 0.01
                    or min(a.ZMax, b.ZMax) - max(a.ZMin, b.ZMin) < 0.01):
                continue
            rk = [k for k in (i, j) if bb[k][0].Name in OSIE_RUR]
            if rk:                              # karby: odleglosc od osi zamiast bryly
                os_r, pr = OSIE_RUR[bb[rk[0]][0].Name]
                d = os_r.distToShape(bb[i + j - rk[0]][1])[0]
                if d < pr - 0.02:
                    wynik.append((bb[i][0].Name, bb[j][0].Name, pr - d))
                continue
            v = abs(bb[i][1].common(bb[j][1]).Volume)
            if v > tol:
                wynik.append((bb[i][0].Name, bb[j][0].Name, v))
    return wynik


KOLIZJE = kontrola_kolizji() if KONTROLA else []
if KONTROLA:
    App.Console.PrintMessage("K63 kolizje: %d\n" % len(KOLIZJE))
for _k in KOLIZJE:
    App.Console.PrintError("K63 KOLIZJA %s / %s: %.2f mm3\n" % _k)
for _b in BLEDY:
    App.Console.PrintError("K63 NIEPOPRAWNA BRYLA: %s\n" % _b)
App.Console.PrintMessage("K63 gotowe: %d czesci, bledne bryly: %d\n"
                         % (len(CZESCI), len(BLEDY)))

if App.GuiUp:
    try:
        _w3d = Gui.activeDocument().activeView()
        _w3d.viewIsometric()
        _w3d.fitAll()
    except Exception:
        pass

doc.recompute()
