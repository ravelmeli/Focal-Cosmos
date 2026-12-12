import json
W, H = 1080, 1920
def sh(a, b, els, cam=None, **kw):
    d = {"start": a, "end": b, "els": els}
    if cam: d["cam"] = cam
    d.update(kw); return d
def r(a, t): return round(t - a, 2)
S = []
JUP = {"kind": "jupiter", "seed": 5}
BG = {"type": "planet", **JUP, "x": 540, "y": 2150, "r": 900, "light": -1.6, "spin": .02}
SUN = {"type": "sun", "x": 90, "y": 1780, "r": 18}
# 1 hook 0-8.9
a, b = 0, 8.9
S.append(sh(a, b, [
  {"type": "planet", **JUP, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "astronaut", "x": 300, "y": 950, "s": 150, "vx": 8, "vy": 16, "rot": .3},
  {"type": "title", "text": "EXOLUNES ?", "sub": "WEBB EN A PEUT-ÊTRE TROUVÉ TROIS", "tx": 80, "ty": 330, "t0": .3, "dur": 2.4},
  {"type": "label", "text": "aucune lune confirmée hors de chez nous", "size": 36, "x": .5, "y": .17, "t0": 3.0, "dur": 2.8},
  {"type": "label", "text": "Webb en repère peut-être trois", "size": 44, "x": .5, "y": .24, "tone": "yellow", "t0": 6.0, "dur": 2.8}],
  {"zoomFrom": 1, "zoomTo": 1.08}))
# 2 Orion 8.9-21.6
a, b = 8.9, 21.6
S.append(sh(a, b, [
  BG, SUN,
  {"type": "evidence", "src": "media/PIA04227.jpg", "credit": "NASA/JPL · Hubble", "tag": "NÉBULEUSE D'ORION (ILLUSTRATION · HUBBLE)", "x": .5, "y": .24, "w": 760, "h": 634, "t0": r(a, 9.4), "dur": 11.8, "zoom": .05},
  {"type": "counter", "label": "DISTANCE (ENV.)", "from": 0, "to": 1500, "unit": "années-lumière", "x": .06, "y": .5, "t0": r(a, 11.2), "t1": 1.6},
  {"type": "pill", "text": "STORM 58 · JEUNE GÉANTE GAZEUSE", "size": 34, "x": .06, "y": .62, "t0": r(a, 14.0)},
  {"type": "counter", "label": "MASSE (ENV.)", "from": 0, "to": 8.5, "unit": "× Jupiter", "decimals": 1, "x": .06, "y": .7, "t0": r(a, 16.6), "t1": 1.4},
  {"type": "pill", "text": "ÂGE : ~1 MILLION D'ANNÉES", "size": 34, "x": .06, "y": .82, "t0": r(a, 19.4)}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 3 baisses 21.6-31.4
a, b = 21.6, 31.4
S.append(sh(a, b, [
  BG, SUN,
  {"type": "label", "text": "pendant que Webb l'observe", "size": 40, "x": .5, "y": .08, "t0": r(a, 22.0), "dur": 2.2},
  {"type": "big", "text": "4 BAISSES DE LUMIÈRE", "size": 74, "x": .5, "y": .18, "tone": "yellow", "t0": r(a, 23.7), "dur": 3.4},
  {"type": "counter", "label": "EN", "from": 0, "to": 1.5, "unit": "jour", "decimals": 1, "x": .06, "y": .3, "t0": r(a, 24.8), "t1": 1.0},
  {"type": "label", "text": "des petites éclipses", "size": 44, "x": .5, "y": .44, "t0": r(a, 26.0), "dur": 1.8},
  {"type": "big", "text": "3 LUNES CANDIDATES", "size": 80, "x": .5, "y": .54, "tone": "yellow", "t0": r(a, 28.5), "dur": 2.9}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 4 periodes 31.4-42.7
a, b = 31.4, 42.7
S.append(sh(a, b, [
  BG, SUN,
  {"type": "label", "text": "leurs tours seraient très courts", "size": 42, "x": .5, "y": .08, "t0": r(a, 31.8), "dur": 2.6},
  {"type": "pill", "text": "~0,82 JOUR", "size": 44, "x": .06, "y": .2, "t0": r(a, 33.2)},
  {"type": "pill", "text": "~1,5 JOUR", "size": 44, "x": .06, "y": .28, "t0": r(a, 34.8)},
  {"type": "pill", "text": "~3 JOURS", "size": 44, "x": .06, "y": .36, "t0": r(a, 35.8)},
  {"type": "label", "text": "plus grosses que la Terre", "size": 44, "x": .5, "y": .5, "tone": "yellow", "t0": r(a, 36.8), "dur": 2.6},
  {"type": "label", "text": "seule la plus rapide vue 2 fois", "size": 38, "x": .5, "y": .58, "t0": r(a, 38.8), "dur": 3.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 5 evenement 42.7-49.1
a, b = 42.7, 49.1
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "POURQUOI C'EST UN ÉVÉNEMENT", "tone": "green", "x": .5, "y": .08, "rot": -.05, "size": 56, "t0": .05, "dur": 2.6},
  {"type": "counter", "label": "EXOPLANÈTES CONFIRMÉES (PRÈS DE)", "from": 0, "to": 6500, "unit": "", "x": .06, "y": .22, "t0": r(a, 44.4), "t1": 1.6},
  {"type": "big", "text": "0 EXOLUNE CONFIRMÉE", "size": 80, "x": .5, "y": .4, "tone": "yellow", "t0": r(a, 47.4), "dur": 1.7}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 6 etude 49.1-59.7
a, b = 49.1, 59.7
S.append(sh(a, b, [
  BG, SUN,
  {"type": "pill", "text": "THE ASTROPHYSICAL JOURNAL LETTERS", "size": 34, "x": .06, "y": .1, "t0": r(a, 49.6)},
  {"type": "pill", "text": "CENTRE HARVARD-SMITHSONIAN (CFA)", "size": 34, "x": .06, "y": .18, "t0": r(a, 52.6)},
  {"type": "pill", "text": "PROGRAMME : MARY ANNE LIMBACH · MICHIGAN", "size": 30, "x": .06, "y": .26, "t0": r(a, 55.6)},
  {"type": "evidence", "src": "media/GSFC_20171208_Archive_e000357.jpg", "credit": "NASA/GSFC", "tag": "TÉLESCOPE WEBB (AVANT LANCEMENT)", "x": .5, "y": .52, "w": 420, "h": 560, "t0": r(a, 50.6), "dur": 9.0, "zoom": .04}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 7 a verifier 59.7-72.4
a, b = 59.7, 72.4
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "À VÉRIFIER", "tone": "yellow", "x": .5, "y": .08, "rot": -.05, "size": 90, "t0": .1, "dur": 2.6},
  {"type": "big", "text": "RIEN N'EST CONFIRMÉ", "size": 70, "x": .5, "y": .2, "tone": "red", "t0": r(a, 61.5), "dur": 3.0},
  {"type": "pill", "text": "DES AMAS DE POUSSIÈRE ?", "size": 38, "x": .06, "y": .32, "t0": r(a, 62.8)},
  {"type": "pill", "text": "D. KIPPING : « QUESTION EN SUSPENS »", "size": 32, "x": .06, "y": .4, "t0": r(a, 65.8)},
  {"type": "label", "text": "il faudra observer STORM 58 de nouveau", "size": 38, "x": .5, "y": .54, "tone": "yellow", "t0": r(a, 69.2), "dur": 3.0}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 8 fin 72.4-81.87
a, b = 72.4, 81.87
S.append(sh(a, b, [
  {"type": "planet", **JUP, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "label", "text": "ce qu'il faut retenir", "size": 52, "x": .5, "y": .1, "tone": "yellow", "t0": r(a, 72.5), "dur": 1.8},
  {"type": "big", "text": "PREMIÈRES EXOLUNES", "size": 84, "x": .5, "y": .2, "tone": "yellow", "t0": r(a, 73.6), "dur": 2.4},
  {"type": "big", "text": "PEUT-ÊTRE", "size": 110, "x": .5, "y": .3, "tone": "yellow", "t0": r(a, 75.6), "dur": 2.4},
  {"type": "label", "text": "pas encore prouvé", "size": 46, "x": .5, "y": .4, "t0": r(a, 77.0), "dur": 1.8},
  {"type": "big", "text": "ABONNE-TOI", "size": 150, "x": .5, "y": .5, "tone": "red", "t0": r(a, 79.6)}],
  {"zoomFrom": 1.1, "zoomTo": 1.0}, trans="fade"))
json.dump({"width": W, "height": H, "fps": 30, "k": 1, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)): assert abs(S[i]["start"] - S[i-1]["end"]) < .02, i
