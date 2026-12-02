import json
W, H = 1080, 1920
EAR = {"kind": "earth", "seed": 2}
def sh(a, b, els, cam=None, **kw):
    d = {"start": a, "end": b, "els": els}
    if cam: d["cam"] = cam
    d.update(kw); return d
def r(a, t): return round(t - a, 2)
S = []
CR = "NASA/JPL"
BG = {"type": "planet", **EAR, "x": 540, "y": 2150, "r": 900, "light": -1.6, "spin": .02}
# 1 hook
a, b = 0, 8.8
S.append(sh(a, b, [
  {"type": "planet", **EAR, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03},
  {"type": "title", "text": "TERRA", "sub": "LE SATELLITE S'ARRÊTE", "tx": 80, "ty": 330, "t0": .3, "dur": 2.2},
  {"type": "label", "text": "hier · NASA", "size": 50, "x": .5, "y": .17, "t0": 2.6, "dur": 2.0},
  {"type": "counter", "label": "ANS D'OBSERVATION DE LA TERRE", "from": 0, "to": 27, "unit": "presque", "x": .06, "y": .27, "t0": r(a, 3.4), "t1": 1.6},
  {"type": "stamp", "text": "PRÉVU : 6 ANS", "tone": "yellow", "x": .5, "y": .42, "rot": -.06, "size": 90, "t0": r(a, 6.2), "dur": 2.4}],
  {"zoomFrom": 1, "zoomTo": 1.08}))
# 2 lancement
a, b = 8.8, 17.5
S.append(sh(a, b, [
  BG,
  {"type": "big", "text": "18 DÉC. 1999", "size": 100, "x": .5, "y": .08, "tone": "yellow", "t0": r(a, 10.1), "dur": 4.4},
  {"type": "evidence", "src": "media/PIA22836.jpg", "credit": CR + " · MISR", "tag": "TERRA · 100 000E ORBITE (OCT. 2018) · MISR", "x": .5, "y": .38, "w": 560, "h": 720, "t0": r(a, 10.4), "dur": 7.0, "zoom": .04},
  {"type": "counter", "label": "MISSION PRÉVUE", "from": 0, "to": 6, "unit": "ans env.", "x": .06, "y": .74, "t0": r(a, 11.0), "t1": .8},
  {"type": "label", "text": "plus de 4 fois plus", "size": 54, "x": .5, "y": .86, "tone": "yellow", "t0": r(a, 15.0), "dur": 2.4}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 3 instruments
a, b = 17.5, 32.2
S.append(sh(a, b, [
  BG,
  {"type": "label", "text": "À BORD : 5 INSTRUMENTS", "size": 50, "x": .5, "y": .08, "tone": "yellow", "t0": .05, "dur": 4.8},
  {"type": "options", "title": "INSTRUMENTS", "sc": 1.4, "x": .06, "y": .15, "t0": r(a, 18.8), "dur": 3.8, "items": [{"text": "ASTER", "at": 0.3}, {"text": "CERES", "at": 1.0}, {"text": "MISR", "at": 1.7}, {"text": "MODIS", "at": 2.4}, {"text": "MOPITT", "at": 3.0}]},
  {"type": "evidence", "src": "media/PIA23546.jpg", "credit": CR + " · Terra", "tag": "INCENDIES EN AMAZONIE · TERRA (2019)", "x": .5, "y": .38, "w": 900, "h": 600, "t0": r(a, 22.5), "dur": 4.6, "zoom": .05},
  {"type": "evidence", "src": "media/PIA03857.jpg", "credit": CR + " · ASTER", "tag": "GLACIER D'ALETSCH · ASTER (2001)", "x": .5, "y": .38, "w": 760, "h": 715, "t0": r(a, 27.2), "dur": 5.0, "zoom": .05},
  {"type": "label", "text": "forêts · incendies · glace · nuages · atmosphère", "size": 34, "x": .5, "y": .72, "t0": r(a, 22.6), "dur": 4.2},
  {"type": "pill", "text": "MODIS : DES MILLIERS D'ÉTUDES (PRESSE)", "size": 36, "x": .06, "y": .8, "t0": r(a, 26.8)}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 4 arret
a, b = 32.2, 50.7
S.append(sh(a, b, [
  BG,
  {"type": "big", "text": "1ER DÉCEMBRE 2026", "size": 90, "x": .5, "y": .1, "tone": "yellow", "t0": r(a, 32.4), "dur": 3.6},
  {"type": "stamp", "text": "OBSERVATIONS ARRÊTÉES", "tone": "red", "x": .5, "y": .22, "rot": -.05, "size": 64, "t0": r(a, 33.0), "dur": 3.0},
  {"type": "label", "text": "pourquoi ?", "size": 56, "x": .5, "y": .32, "tone": "yellow", "t0": r(a, 36.2), "dur": 1.0},
  {"type": "pill", "text": "SYSTÈMES VIEILLISSANTS", "size": 40, "x": .06, "y": .4, "t0": r(a, 37.0)},
  {"type": "pill", "text": "ORBITE QUI DÉRIVE", "size": 40, "tone": "red", "x": .06, "y": .48, "t0": r(a, 38.0)},
  {"type": "label", "text": "assez de carburant pour un arrêt ordonné", "size": 38, "x": .5, "y": .58, "t0": r(a, 39.4), "dur": 4.8},
  {"type": "label", "text": "le carburant abaissera son orbite", "size": 40, "x": .5, "y": .66, "t0": r(a, 44.9), "dur": 3.0},
  {"type": "big", "text": "JANVIER 2027", "size": 100, "x": .5, "y": .78, "tone": "yellow", "t0": r(a, 47.4), "dur": 3.0},
  {"type": "label", "text": "tous les systèmes éteints", "size": 42, "x": .5, "y": .85, "t0": r(a, 48.0), "dur": 2.4}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 5 bonne nouvelle
a, b = 50.7, 64.8
S.append(sh(a, b, [
  BG,
  {"type": "stamp", "text": "LA BONNE NOUVELLE", "tone": "green", "x": .5, "y": .1, "rot": -.05, "size": 70, "t0": .05, "dur": 2.0},
  {"type": "pill", "text": "ARCHIVES PUBLIQUES ET GRATUITES", "size": 40, "x": .06, "y": .22, "t0": r(a, 51.7)},
  {"type": "pill", "text": "AQUA (2002) : SON PROPRE MODIS", "size": 40, "x": .06, "y": .32, "t0": r(a, 55.0)},
  {"type": "label", "text": "d'autres satellites prennent le relais", "size": 40, "x": .5, "y": .44, "tone": "yellow", "t0": r(a, 56.0), "dur": 2.6},
  {"type": "pill", "text": "CONTINUITÉ : INSTRUMENT VIIRS (NASA)", "size": 38, "tone": "red", "x": .06, "y": .56, "t0": r(a, 59.4)}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 6 attention
a, b = 64.8, 73.1
S.append(sh(a, b, [
  BG,
  {"type": "stamp", "text": "À VÉRIFIER", "tone": "yellow", "x": .5, "y": .14, "rot": -.06, "size": 100, "t0": r(a, 65.0), "dur": 3.4},
  {"type": "label", "text": "date d'annonce : les sources divergent", "size": 40, "x": .5, "y": .28, "t0": r(a, 65.6), "dur": 3.4},
  {"type": "label", "text": "beaucoup de sites d'actualité, peu de NASA", "size": 38, "x": .5, "y": .35, "t0": r(a, 68.6), "dur": 3.0},
  {"type": "label", "text": "vérifie sur les pages de la NASA", "size": 46, "x": .5, "y": .44, "tone": "yellow", "t0": r(a, 70.4), "dur": 2.4}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 7 fin
a, b = 73.1, 84.59
S.append(sh(a, b, [
  {"type": "planet", **EAR, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03},
  {"type": "label", "text": "ce qu'il faut retenir", "size": 52, "x": .5, "y": .1, "tone": "yellow", "t0": r(a, 73.2), "dur": 1.5},
  {"type": "counter", "label": "PRÉVU", "from": 0, "to": 6, "unit": "ans", "x": .06, "y": .18, "t0": r(a, 74.9), "t1": .6},
  {"type": "counter", "label": "RÉEL", "from": 0, "to": 27, "unit": "ans", "x": .06, "y": .27, "t0": r(a, 77.0), "t1": .9},
  {"type": "label", "text": "ses données serviront encore longtemps", "size": 42, "x": .5, "y": .4, "t0": r(a, 78.4), "dur": 2.4},
  {"type": "big", "text": "ABONNE-TOI", "size": 150, "x": .5, "y": .5, "tone": "red", "t0": r(a, 81.4)}],
  {"zoomFrom": 1.1, "zoomTo": 1.0}, trans="fade"))
json.dump({"width": W, "height": H, "fps": 30, "k": 1, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)): assert abs(S[i]["start"] - S[i-1]["end"]) < .02, i
