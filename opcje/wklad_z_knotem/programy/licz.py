# -*- coding: utf-8 -*-
"""Tabele z README: wysokość półki (HETP) wkładów z siatki w rurze 60 mm przy 2,5 kW. Uruchomienie: python licz.py (1-3 minuty na 4 rdzeniach).
Pakiety: numpy, scipy, shapely, pillow. Wynik: tabela na ekranie i plik wyniki.json."""
import json,os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import wklady as M
KSZTALTY={'rulon, fala 2 x 4 mm':('rulon_sinus',.3,dict(HF=2.,LAM=4.)),'pakiet pasków, trapez 2,3 x 4,6 mm':('pakiet',.3,dict(HF=2.3,LAM=4.6)),'plaster miodu, kanał 2 mm':('plaster',.3,dict(d=2.)),
 'pakiet pasków, trapez 2 x 4 mm':('pakiet',.3,dict(HF=2.,LAM=4.)),'rulon, fala 2,3 x 4,6 mm':('rulon_sinus',.3,dict(HF=2.3,LAM=4.6)),'rulon, fala 2,6 x 5,2 mm':('rulon_sinus',.3,dict(HF=2.6,LAM=5.2)),
 'rulon, fala 3 x 5 mm':('rulon_sinus',.3,dict(HF=3.,LAM=5.)),'rulon, trapez 2,3 x 4,6 mm':('rulon_trapez',.3,dict(HF=2.3,LAM=4.6)),'rulon, trapez 2,6 x 5,2 mm':('rulon_trapez',.3,dict(HF=2.6,LAM=5.2)),
 'rulon, trapez 2,4 x 4,8 mm, drut 0,2 mm':('rulon_trapez',.4,dict(HF=2.4,LAM=4.8))}
SZ=lambda g:dict(rura='pelna',szcz=g*1e-3)
PELNE={'staranny':{},'średni':dict(sig=.10,sig_c=.05,sig_L=.3),'słabe mieszanie w siatce':dict(mn=.1),'10% kanałów zatkanych':dict(dziury=.1),'szczelina 0,05 mm':SZ(.05),'szczelina 0,07 mm':SZ(.07),'szczelina 0,1 mm':SZ(.1)}
def main():
    D=dict(zip(KSZTALTY,M.przygotuj_wiele(list(KSZTALTY.values())))); z=[];kto=[]
    for i,(n,d) in enumerate(D.items()):
        for q,u in PELNE.items():
            if i>2 and q not in('staranny','słabe mieszanie w siatce'): continue
            u=dict(u); mn=u.pop('mn',1.); z.append(((d,M.knot(d,dw=.2 if 'drut' in n else .15,mn=mn)['kL']),u)); kto.append((n,q))
    w=M.licz(z,os.cpu_count() or 4); W={}
    for (n,q),x in zip(kto,w): W.setdefault(n,{})[q]=round(float(x['HETP']),1)
    out={}
    for n,d in D.items():
        out[n]=dict(kanaly=len(d['A']),srednica_hydrauliczna_mm=round(float((d['dh']*d['A']).sum()/d['A'].sum()),2),udzial_siatki=round(float(d['udz']),2),moc_do_ktorej_siatka_przenosi_ciecz_W=round(float(M.knot(d,dw=.2 if 'drut' in n else .15)['Pmax'])),HETP_mm=W[n],wymiary={a:round(float(b),3) for a,b in d['opis'].items()})
        print(n,out[n],flush=True)
    json.dump(out,open(os.path.join(M.TU,'wyniki.json'),'w',encoding='utf-8'),indent=1,ensure_ascii=False)
if __name__=='__main__': main()
