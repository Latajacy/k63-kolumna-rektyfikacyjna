# -*- coding: utf-8 -*-
"""Wkład z knotem: rulon z gładkiego i karbowanego paska siatki, model FreeCAD (Latajacy, CC BY 4.0).
Uruchomienie w tym folderze: freecad wklad_freecad.py
Zmienna K63_WYNIK zmienia miejsce i nazwę plików. Wymiary są na początku pliku geometria.py. Potrzebny jest numpy."""
import os,sys,traceback; sys.path.insert(0,os.environ.get("K63_FOLDER",os.getcwd()))
import numpy as np, geometria as G, FreeCAD as App, FreeCADGui as Gui, Part
from PySide import QtCore
V=App.Vector; WYN=os.environ.get("K63_WYNIK",os.path.join(os.getcwd(),"K63_wklad_z_knotem"))
def linia(p):
    c=Part.BSplineCurve(); c.interpolate([V(float(a),float(b),0) for a,b in p]); return c.toShape()
def pasek(c,co,k=60):          # pasek z krótkich odcinków: jeden długi rulon wyświetla się bardzo wolno, a FreeCAD źle liczy jego objętość
    a,b=G.brzegi(c,G.T-.02); i=np.unique(np.r_[np.arange(0,len(c),co),len(c)-1]); a,b=a[i],b[i]; L=[]
    for j in range(0,len(a)-1,k):
        p,q=a[j:j+k+1],b[j:j+k+1]
        if len(p)<4: p,q=a[-5:],b[-5:]
        w=Part.Wire([linia(p),Part.makeLine(V(*p[-1],0),V(*q[-1],0)),linia(q[::-1]),Part.makeLine(V(*q[0],0),V(*p[0],0))])
        f=Part.Face(w); f.validate(); L.append(f.extrude(V(0,0,G.H)))
    assert all(x.isValid() for x in L); return Part.makeCompound(L)
def mat(k,tr=0,po=.7):
    m=App.Material(); m.DiffuseColor=(*k,0.); m.AmbientColor=(*(c*.55 for c in k),0.); m.SpecularColor=(po*.55,)*3+(0.,); m.Shininess=.25+.5*po; m.Transparency=tr/100.; return m
def dodaj(doc,gr,n,lab,sh,m):
    o=doc.addObject("Part::Feature",n); o.Shape=sh; o.Label=lab; v=o.ViewObject; v.ShapeAppearance=(m,); v.LineColor=(.25,.27,.3); v.LineWidth=1.; v.DisplayMode="Shaded"; v.Deviation=.1; gr.addObject(o); return o
def main():
    (S,x),(Sf,f)=G.paski(); g=pasek(x,6); w=pasek(f,3,20); doc=App.newDocument("K63_wklad_z_knotem"); doc.CreatedBy="Latajacy"; doc.License="Creative Commons Attribution 4.0"; doc.LicenseURL="https://creativecommons.org/licenses/by/4.0/"; doc.Comment="Obliczenia, a nie pomiary. Wkładu nikt jeszcze nie zbudował."
    SR,ZL,RU=mat((.80,.82,.85)),mat((.86,.74,.55)),mat((.62,.80,.92),65,.9)
    gr=doc.addObject("App::DocumentObjectGroup","KRAZEK"); gr.Label="Jeden krążek"
    dodaj(doc,gr,"Gladki","Gładki pasek siatki",g,SR); dodaj(doc,gr,"Karbowany","Karbowany pasek siatki",w,ZL)
    s2=doc.addObject("App::DocumentObjectGroup","STOS"); s2.Label="Trzy krążki w rurze (włącz spacją)"; ob=[]
    for i in range(3):
        for sh,n,l,m in ((g,"G","gładki",SR),(w,"F","karbowany",ZL)):
            q=sh.copy(); p=App.Placement(V(0,0,i*G.H),App.Rotation(V(0,0,1),50*i))
            if i%2: p=App.Placement(V(0,0,(i+1)*G.H),App.Rotation(V(1,0,0),180))      # odwrócony: zwoje biegną w drugą stronę
            q.Placement=p; ob.append(dodaj(doc,s2,"%s%d"%(n,i+1),"Krążek %d: %s"%(i+1,l),q,m))
    r=Part.makeCylinder(32,3*G.H+20,V(0,0,-10)).cut(Part.makeCylinder(30,3*G.H+20,V(0,0,-10))); ob.append(dodaj(doc,s2,"Rura","Rura, 60 mm wewnątrz",r,RU))
    doc.recompute(); [setattr(o.ViewObject,"Visibility",False) for o in ob]
    vw=Gui.activeDocument().activeView(); vw.viewIsometric(); vw.fitAll(); Gui.updateGui(); vw.saveImage(WYN+"_podglad.png",1200,900,"White"); doc.saveAs(WYN+".FCStd"); Part.export([doc.Gladki,doc.Karbowany],WYN+".step")
    bb=g.BoundBox; return "gladki %s %.1f cm3, karbowany %s %.1f cm3, srednica %.2f x %.2f"%(g.isValid(),g.Volume/1e3,w.isValid(),w.Volume/1e3,bb.XLength,bb.YLength)
def start():
    try: s=main()
    except Exception: s=traceback.format_exc()
    open(WYN+"_log.txt","w").write(s); os._exit(0)
QtCore.QTimer.singleShot(1500,start)
