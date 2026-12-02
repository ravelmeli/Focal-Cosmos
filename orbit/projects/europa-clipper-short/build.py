import json
W, H = 1080, 1920
EAR = {"kind": "earth", "seed": 2}
JUP = {"kind": "jupiter", "seed": 3}
def sh(a, b, els, cam=None, **kw):
    d = {"start": a, "end": b, "els": els}
    if cam: d["cam"] = cam
    d.update(kw); return d
def r(a, t): return round(t - a, 2)
S = []
CR = "NASA/JPL-Caltech"
# 1 hook 0-8.6
a, b = 0, 8.6
S.append(sh(a, b, [
  {"type": "planet", **EAR, "x": 560, "y": 1500, "r": 640, "light": 2.6, "spin": .03},
  {"type": "rocket", "x": 260, "y": 1050, "s": 160, "rot": .7, "vx": 20, "vy": 14},
  {"type": "title", "text": "EUROPA CLIPPER", "sub": "SURVOL DE LA TERRE", "tx": 80, "ty": 330, "t0": .3, "dur": 2.0},
  {"type": "label", "text": "demain · une sonde de la NASA", "size": 50, "x": .5, "y": .17, "t0": 2.4, "dur": 2.4},
  {"type": "counter", "label": "ALTITUDE AU PLUS PRÈS", "from": 0, "to": 3000, "unit": "km env.", "x": .06, "y": .27, "t0": r(a, 3.0), "t1": 1.6},
  {"type": "label", "text": "elle ne revient pas pour dire bonjour", "size": 44, "x": .5, "y": .38, "tone": "yellow", "t0": r(a, 6.2), "dur": 2.4}],
  {"zoomFrom": 1, "zoomTo": 1.08}))
# 2 sonde + Europe 8.6-16.3
a, b = 8.6, 16.3
S.append(sh(a, b, [
  {"type": "planet", **JUP, "x": 540, "y": 2050, "r": 900, "light": -1.6, "spin": .02},
  {"type": "tag", "text": "EUROPA CLIPPER · NASA", "x": .05, "y": .1, "t0": .1},
  {"type": "evidence", "src": "media/PIA26445.jpg", "credit": CR + " · illustration", "tag": "ILLUSTRATION · EUROPA CLIPPER ET EUROPE", "x": .5, "y": .3, "w": 860, "h": 860, "t0": r(a, 10.4), "dur": 5.9, "zoom": .05},
  {"type": "big", "text": "EUROPE", "size": 130, "x": .5, "y": .6, "tone": "yellow", "t0": r(a, 12.4)},
  {"type": "label", "text": "une lune de Jupiter · un océan sous la glace", "size": 38, "x": .5, "y": .68, "t0": r(a, 13.0), "dur": 3.0}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 3 date 16.3-26.6
a, b = 16.3, 26.6
S.append(sh(a, b, [
  {"type": "planet", **EAR, "x": 540, "y": 2150, "r": 900, "light": -1.6, "spin": .02},
  {"type": "big", "text": "3 DÉCEMBRE 2026", "size": 96, "x": .5, "y": .15, "tone": "yellow", "t0": r(a, 16.9), "dur": 3.4},
  {"type": "label", "text": "jeudi · elle repasse près de la Terre", "size": 44, "x": .5, "y": .24, "t0": r(a, 17.8), "dur": 2.4},
  {"type": "pill", "text": "PLUS PROCHE ≈ 15 H 14 (CÔTE EST USA)", "size": 40, "x": .06, "y": .36, "t0": r(a, 20.3)},
  {"type": "pill", "text": "AU-DESSUS DE L'AFRIQUE DE L'OUEST", "size": 40, "tone": "red", "x": .06, "y": .44, "t0": r(a, 23.0)}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 4 raccourci 26.6-41.9
a, b = 26.6, 41.9
S.append(sh(a, b, [
  {"type": "planet", **EAR, "x": 540, "y": 2150, "r": 900, "light": -1.6, "spin": .02},
  {"type": "rocket", "x": 200, "y": 1150, "s": 160, "rot": .6, "vx": 26, "vy": 18},
  {"type": "label", "text": "pourquoi revenir sur Terre ?", "size": 50, "x": .5, "y": .1, "tone": "yellow", "t0": .04, "dur": 3.0},
  {"type": "big", "text": "UN RACCOURCI", "size": 120, "x": .5, "y": .22, "tone": "yellow", "t0": r(a, 29.7), "dur": 2.0},
  {"type": "label", "text": "la gravité de la Terre comme une fronde", "size": 40, "x": .5, "y": .32, "t0": r(a, 31.6), "dur": 2.7},
  {"type": "pill", "text": "ELLE NE DÉPENSE PRESQUE RIEN", "size": 40, "x": .06, "y": .42, "t0": r(a, 34.6)},
  {"type": "pill", "text": "ELLE GAGNE DE L'ÉNERGIE", "size": 40, "tone": "red", "x": .06, "y": .5, "t0": r(a, 36.6)},
  {"type": "stamp", "text": "2E ET DERNIER PASSAGE", "tone": "yellow", "x": .5, "y": .66, "rot": -.06, "size": 62, "t0": r(a, 39.0), "dur": 2.8}],
  {"zoomFrom": 1.0, "zoomTo": 1.06}))
# 5 instruments 41.9-53.1
a, b = 41.9, 53.1
S.append(sh(a, b, [
  {"type": "planet", **EAR, "x": 540, "y": 2150, "r": 900, "light": -1.6, "spin": .02},
  {"type": "label", "text": "pas qu'un détour", "size": 58, "x": .5, "y": .08, "tone": "yellow", "t0": .06, "dur": 1.2},
  {"type": "evidence", "src": "media/PIA26433.jpg", "credit": CR + " · illustration", "tag": "ILLUSTRATION · LA PLUS GRANDE SONDE PLANÉTAIRE DE LA NASA", "x": .5, "y": .25, "w": 940, "h": 529, "t0": r(a, 43.0), "dur": 10.0, "zoom": .05},
  {"type": "counter", "label": "INSTRUMENTS ACTIFS", "from": 0, "to": 9, "unit": "", "x": .06, "y": .5, "t0": r(a, 43.6), "t1": .8},
  {"type": "label", "text": "calibration du magnétomètre", "size": 44, "x": .5, "y": .63, "t0": r(a, 47.2), "dur": 3.2},
  {"type": "label", "text": "avec le champ magnétique de la Terre", "size": 38, "x": .5, "y": .69, "tone": "yellow", "t0": r(a, 49.0), "dur": 3.0}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 6 Jupiter 53.1-63.2
a, b = 53.1, 63.2
S.append(sh(a, b, [
  {"type": "planet", **JUP, "x": 540, "y": 2050, "r": 900, "light": -1.6, "spin": .02},
  {"type": "label", "text": "ensuite : direction Jupiter", "size": 50, "x": .5, "y": .1, "t0": .1, "dur": 2.4},
  {"type": "big", "text": "AVRIL 2030", "size": 120, "x": .5, "y": .22, "tone": "yellow", "t0": r(a, 55.0), "dur": 3.4},
  {"type": "label", "text": "arrivée prévue", "size": 46, "x": .5, "y": .3, "t0": r(a, 56.0), "dur": 2.0},
  {"type": "counter", "label": "SURVOLS D'EUROPE", "from": 0, "to": 50, "unit": "env.", "x": .06, "y": .42, "t0": r(a, 58.4), "t1": 1.4},
  {"type": "label", "text": "son océan pourrait-il être habitable ?", "size": 42, "x": .5, "y": .56, "tone": "yellow", "t0": r(a, 60.0), "dur": 3.0}],
  {"zoomFrom": 1.0, "zoomTo": 1.06}))
# 7 attention 63.2-70.5
a, b = 63.2, 70.5
S.append(sh(a, b, [
  {"type": "planet", **EAR, "x": 540, "y": 2150, "r": 900, "light": -1.6, "spin": .02},
  {"type": "stamp", "text": "À VÉRIFIER", "tone": "yellow", "x": .5, "y": .15, "rot": -.06, "size": 100, "t0": r(a, 63.4), "dur": 3.4},
  {"type": "label", "text": "altitude et heure : varient selon les sources", "size": 38, "x": .5, "y": .3, "t0": r(a, 64.2), "dur": 3.2},
  {"type": "label", "text": "vérifie sur la page de la NASA", "size": 46, "x": .5, "y": .38, "tone": "yellow", "t0": r(a, 67.8), "dur": 2.4}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 8 fin 70.5-79.76
a, b = 70.5, 79.76
S.append(sh(a, b, [
  {"type": "planet", **EAR, "x": 560, "y": 1500, "r": 640, "light": 2.6, "spin": .03},
  {"type": "rocket", "x": 260, "y": 1050, "s": 160, "rot": .7, "vx": 20, "vy": 14},
  {"type": "label", "text": "ce qu'il faut retenir", "size": 52, "x": .5, "y": .12, "tone": "yellow", "t0": r(a, 70.6), "dur": 1.6},
  {"type": "label", "text": "pour aller très loin", "size": 54, "x": .5, "y": .2, "t0": r(a, 72.1), "dur": 1.4},
  {"type": "big", "text": "REVENIR PRÈS", "size": 120, "x": .5, "y": .3, "tone": "yellow", "t0": r(a, 73.4), "dur": 2.4},
  {"type": "big", "text": "ABONNE-TOI", "size": 150, "x": .5, "y": .42, "tone": "red", "t0": r(a, 77.0)}],
  {"zoomFrom": 1.1, "zoomTo": 1.0}, trans="fade"))
json.dump({"width": W, "height": H, "fps": 30, "k": 1, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)): assert abs(S[i]["start"] - S[i-1]["end"]) < .02, i
