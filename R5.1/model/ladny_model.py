# -*- coding: utf-8 -*-
"""Zapisuje model K63 jako gotowy plik FreeCAD: polskie nazwy, kolory materialow, ukryta grupa z przekrojem i obrazki.
Uruchomienie z interfejsem FreeCAD:  K63_MAKRO=K63_R51_kompletna.py K63_WYNIK=folder/nazwa freecad ladny_model.py"""
import os, math, traceback
import FreeCAD as App, FreeCADGui as Gui, Part
from PySide import QtCore
MAK, WYN = os.path.abspath(os.environ["K63_MAKRO"]), os.path.abspath(os.environ["K63_WYNIK"])
SL = dict(KOCIOL="Kocioł", BUFOR="Bufor", GLOWICA="Głowica", MOCOWANIE="Mocowanie", KROCIEC="króciec", PLASZCZ="płaszcz", STOZKOWE="stożkowe", STOZEK="stożek", KIESZEN="kieszeń", GORNY="górny", GORNE="górne",
          GORA="góra", DOL="dół", PLYNOWSKAZ="płynowskaz", GRZALKA="grzałka", GRZALKI="grzałki", NOZKA="nóżka", SPLYWU="spływu", OSLONA="osłona", PIERSCIEN="pierścień", WKLADKA="wkładka",
          SRODKOWY="środkowy", SRUBUNEK="śrubunek", SRUBA="śruba", ZAWOR="zawór", ZLACZKA="złączka", CHLODNICY="chłodnicy", WYKLADZINA="wykładzina", PRZOD="przód", TYL="tył", TYLNA="tylna", PRETEM="prętem", WAS="wąs",
          HENITOM="sprężynki", UMOWNY="(objętość)", REFLUKSU="refluksu", PRZEZROCZYSTA="przezroczysta", NAKRETKA="nakrętka", PRZECIWNAKRETKA="przeciwnakrętka", PODGRZEWACZ="palec parowy", USZCZELKA="uszczelka",
          WLOT="wlot", WYLOT="wylot", WODA="woda", ZACZEP="zaczep", OTWARTE="(zawsze otwarte)", DEKIEL="dekiel", KULOWY="kulowy", WIZJER="wizjer", SZKLO="szkło", ZEWN="zewnętrzna")
STALE = {"OLM", "Z1", "Z2", "Z4", "TB", "TG", "TV", "TOLM", "T0", "T10", "U1", "LM", "DN12", "CLAMP", "M16", "M12", "M10", "M8"}
def nazwa(n):
    s = n.replace("G1_4", "G¼").replace("G5_4", "G5/4").replace("2500_2000W", "2,5+2 kW").split("_")
    w = [SL.get(x, x if x in STALE or any(c.isdigit() for c in x) or x in ("G¼",) else x.lower()) for x in s]
    return w[0][:1].upper() + w[0][1:] + ": " + " ".join(w[1:])
SZKLO, WODA, ZLOZE = (.62, .80, .92), (.36, .55, .72), (.80, .74, .60)
def wyglad(n, kol):
    """(kolor, przezroczystosc, polysk) wedlug materialu"""
    if "HENITOM" in n: return ZLOZE, 35, .1
    if "RURKA_PRZEZR" in n or "PLYNOWSKAZ_RURKA" in n: return SZKLO, 45, .9
    if "WIZJER_SZKLO" in n: return SZKLO, 55, .9
    if "WIZJER_USZCZELKA" in n: return (.78, .10, .10), 0, .3
    if "USZCZELKA" in n or "WYKLADZINA" in n: return (.93, .92, .87), 0, .1
    if "SITO" in n: return (.60, .62, .65), 0, .5
    if "SKRAPLACZ" in n: return (.80, .82, .85), 0, .9
    if "OBEJMA" in n and "MOCOW" not in n: return (.66, .68, .71), 0, .8
    if "ZAWOR" in n: return (.72, .16, .14), 0, .6
    if "GRZALKA" in n: return (.78, .46, .25), 0, .7
    if n.startswith("MOCOWANIE"): return (.27, .30, .34), 0, .4
    if "KIESZEN" in n or "SONDA" in n or "NAKRETKA_T" in n: return (.80, .55, .16), 0, .7
    if any(x in n for x in ("TULEJA_POMPY", "PIERSCIEN_TULEI")): return (.86, .52, .20), 0, .7
    if "RURKA_POMPY" in n or "WAS_" in n: return (.24, .56, .42), 0, .7
    if "OSLONA_DNA" in n: return (.45, .36, .60), 0, .6
    return (.79, .81, .84), 0, .9
def mat(k, tr, po):
    m = App.Material(); m.DiffuseColor = (*k, 0.); m.AmbientColor = (*(c*.55 for c in k), 0.); m.SpecularColor = (po*.55,)*3+(0.,); m.Shininess = .25+.5*po; m.Transparency = tr/100.; return m
CIECIE = (.74, .27, .20)
def main():
    p = App.ParamGet("User parameter:BaseApp/Preferences/View")
    for k in ("ShowNaviCube", "CornerCoordSystem"): p.SetBool(k, False)
    App.ParamGet("User parameter:BaseApp/Preferences/NaviCube").SetBool("NaviCubeEnabled", False)
    g = {"__name__": "__main__", "OLM": os.environ.get("K63_OLM", "PROSTY")}; exec(compile(open(MAK, encoding="utf8").read(), MAK, "exec"), g)
    doc, cz = App.ActiveDocument, g["CZESCI"]; korzen = g["KORZEN"]; assert not g["BLEDY"], g["BLEDY"]
    for i, (k, gr) in enumerate(g["GRUPY"].items()): gr.Label = "%d. %s" % (i+1, {"Z1": "Moduł Z1", "Z2": "Moduł Z2", "Z4": "Moduł Z4", "OLM": "OLM, moduł odbioru"}.get(k, SL.get(k, k)))
    korzen.Label = "Kolumna K63"
    prz = doc.addObject("App::DocumentObjectGroup", "PRZEKROJ"); prz.Label = "Przekrój (włącz spacją, ukryj kolumnę)"; pol = []
    bok = Part.makeBox(4000, 2000, 6000, App.Vector(-2000, 0, -500))
    for o in cz:
        n = o.Name; k, tr, po = wyglad(n, None); m = mat(k, tr, po); v = o.ViewObject
        o.Label = nazwa(n); v.ShapeAppearance = (m,); v.LineColor = (.22, .24, .27); v.LineWidth = 1.; v.DisplayMode = "Shaded" if "SKRAPLACZ" in n or "SITO" in n else "Flat Lines"
        b = o.Shape.BoundBox
        if b.YMax <= 1e-6: continue
        s = o.Shape if b.YMin >= -1e-6 or "SKRAPLACZ" in n else o.Shape.common(bok)
        if not s.Faces: continue
        q = doc.addObject("Part::Feature", "P_" + n); q.Shape = s; q.Label = o.Label + " (przekrój)"; prz.addObject(q); pol.append(q); w = q.ViewObject; w.LineColor = v.LineColor; w.LineWidth = 1.; w.DisplayMode = v.DisplayMode
        if s is o.Shape: w.ShapeAppearance = (m,)
        else:
            c = mat(tuple(.25*a+.75*b_ for a, b_ in zip(k, CIECIE)) if "HENITOM" not in n else k, tr if "HENITOM" in n else 0, .1)
            w.ShapeAppearance = tuple(c if isinstance(f.Surface, Part.Plane) and abs(f.BoundBox.YMax) < 1e-4 and abs(f.BoundBox.YMin) < 1e-4 else m for f in s.Faces)
    doc.recompute(); vw = Gui.activeDocument().activeView(); vw.setCameraType("Orthographic")
    def pok(calosc): korzen.ViewObject.Visibility = calosc; prz.ViewObject.Visibility = not calosc; [setattr(o.ViewObject, "Visibility", calosc) for o in cz]; [setattr(o.ViewObject, "Visibility", not calosc) for o in pol]
    def zdj(plik, kier, w, h, z0=None, z1=None, sz=None):
        x, y, z = kier; Gui.updateGui(); r = App.Rotation(App.Vector(y, -x, 0) if x or y else App.Vector(1, 0, 0), App.Vector(0, 0, 1), App.Vector(-x, -y, -z), "ZXY"); vw.setCameraOrientation(r); vw.fitAll()
        if z0 is not None:
            d = 6000.; c = App.Vector(0, 0, (z0+z1)/2) - App.Vector(x, y, z).normalize()*d; u = r.Axis
            vw.setCamera("#Inventor V2.1 ascii\nOrthographicCamera { position %g %g %g orientation %g %g %g %g nearDistance 10 farDistance 12000 aspectRatio 1 focalDistance %g height %g }" % (c.x, c.y, c.z, u.x, u.y, u.z, r.Angle, d, (z1-z0)*min(1., w/h)))
        Gui.updateGui(); vw.saveImage(plik, w, h, "White")
    zb = g["POZ"]["BUFOR"]; pok(True); doc.saveAs(WYN + ".FCStd"); pok(False)
    zdj(WYN + "_przekroj.png", (0, 1, 0), 900, 1800, -60, 2860); zdj(WYN + "_bufor.png", (0, 1, 0), 1400, 1400, zb-40, zb+340); zdj(WYN + "_bufor_3d.png", (-.45, .80, -.42), 1400, 1400, zb-50, zb+350)
    pok(True); zdj(WYN + "_calosc.png", (-.55, .70, -.30), 1000, 1800, -150, 2950)
    vw.viewIsometric(); vw.fitAll(); doc.saveAs(WYN + ".FCStd"); return "%d czesci, %d w przekroju, 0 blednych" % (len(cz), len(pol))
def start():
    try: t = main()
    except Exception: t = traceback.format_exc()
    open(WYN + ".log", "w").write(t); os._exit(0)
start()
