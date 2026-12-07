import json
W, H = 1080, 1920
def sh(a, b, els, cam=None, **kw):
    d = {"start": a, "end": b, "els": els}
    if cam: d["cam"] = cam
    d.update(kw); return d
def r(a, t): return round(t - a, 2)
S = []
CR = "NASA/Joel Kowsky"
EARTH = {"type": "planet", "kind": "earth", "seed": 3, "x": 540, "y": 2150, "r": 900, "light": -1.6, "spin": .02}
MOON = {"type": "planet", "kind": "moon", "seed": 5, "x": 540, "y": 2150, "r": 900, "light": -1.6, "spin": .02}
SUN = {"type": "sun", "x": 90, "y": 1780, "r": 18}
# 1 hook 0-6.3
a, b = 0, 6.3
S.append(sh(a, b, [
  {"type": "planet", "kind": "earth", "seed": 3, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "astronaut", "x": 300, "y": 950, "s": 150, "vx": 8, "vy": 16, "rot": .3},
  {"type": "title", "text": "ROMAN", "sub": "LE TÉLESCOPE QUI OUVRE LA PORTE", "tx": 80, "ty": 330, "t0": .3, "dur": 2.2},
  {"type": "label", "text": "premières images dévoilées aujourd'hui", "size": 40, "x": .5, "y": .17, "t0": 2.8, "dur": 3.2}],
  {"zoomFrom": 1, "zoomTo": 1.08}))
# 2 launch 6.3-17.4
a, b = 6.3, 17.4
S.append(sh(a, b, [
  EARTH, SUN,
  {"type": "evidence", "src": "media/NHQ202608300013-2.jpg", "credit": CR, "tag": "FALCON HEAVY · 30 AOÛT 2026", "x": .5, "y": .24, "w": 940, "h": 514, "t0": r(a, 6.9), "dur": 10.0, "zoom": .05},
  {"type": "big", "text": "30 AOÛT 2026", "size": 92, "x": .5, "y": .5, "tone": "yellow", "t0": r(a, 8.7), "dur": 3.0},
  {"type": "counter", "label": "DISTANCE DE LA TERRE", "from": 0, "to": 1.5, "unit": "million de km", "decimals": 1, "x": .06, "y": .6, "t0": r(a, 11.0), "t1": 1.8},
  {"type": "pill", "text": "POINT DE LAGRANGE L2 · COMME WEBB", "size": 34, "x": .06, "y": .72, "t0": r(a, 14.0)}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 3 pas un deuxieme Webb 17.4-26.8
a, b = 17.4, 26.8
S.append(sh(a, b, [
  EARTH, SUN,
  {"type": "stamp", "text": "PAS UN 2e WEBB", "tone": "red", "x": .5, "y": .1, "rot": -.05, "size": 80, "t0": .05, "dur": 2.6},
  {"type": "counter", "label": "MIROIR (COMME HUBBLE)", "from": 0, "to": 2.4, "unit": "mètres", "decimals": 1, "x": .06, "y": .26, "t0": r(a, 19.4), "t1": 1.4},
  {"type": "label", "text": "même netteté que Hubble", "size": 44, "x": .5, "y": .4, "t0": r(a, 21.9), "dur": 2.4},
  {"type": "counter", "label": "CHAMP DE VISION (AU MOINS)", "from": 0, "to": 100, "unit": "× Hubble", "x": .06, "y": .52, "t0": r(a, 24.0), "t1": 1.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 4 pleine lune 26.8-37.5
a, b = 26.8, 37.5
S.append(sh(a, b, [
  MOON, SUN,
  {"type": "label", "text": "une seule image de Roman", "size": 44, "x": .5, "y": .1, "t0": r(a, 27.4), "dur": 3.0},
  {"type": "big", "text": "> PLEINE LUNE", "size": 110, "x": .5, "y": .2, "tone": "yellow", "t0": r(a, 29.4), "dur": 3.2},
  {"type": "counter", "label": "CAMÉRA (SELON LES SOURCES)", "from": 0, "to": 300, "unit": "mégapixels env.", "x": .06, "y": .36, "t0": r(a, 31.2), "t1": 1.8},
  {"type": "counter", "label": "BALAYAGE DU CIEL (NASA)", "from": 0, "to": 1000, "unit": "× plus vite", "x": .06, "y": .5, "t0": r(a, 33.8), "t1": 1.8}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 5 pourquoi 37.5-54.8
a, b = 37.5, 54.8
S.append(sh(a, b, [
  EARTH, SUN,
  {"type": "label", "text": "Hubble : l'univers par un trou de serrure", "size": 36, "x": .5, "y": .1, "t0": r(a, 39.0), "dur": 3.0},
  {"type": "big", "text": "ROMAN OUVRE LA PORTE", "size": 80, "x": .5, "y": .2, "tone": "yellow", "t0": r(a, 41.5), "dur": 3.8},
  {"type": "pill", "text": "DES CENTAINES DE MILLIONS DE GALAXIES", "size": 34, "x": .06, "y": .34, "t0": r(a, 43.8)},
  {"type": "pill", "text": "DES MILLIERS DE PLANÈTES À TROUVER", "size": 34, "x": .06, "y": .42, "t0": r(a, 46.2)},
  {"type": "pill", "text": "L'ÉNERGIE NOIRE : ON NE SAIT PAS CE QUE C'EST", "size": 32, "x": .06, "y": .5, "t0": r(a, 48.6)},
  {"type": "label", "text": "l'expansion de l'univers accélère", "size": 40, "x": .5, "y": .62, "tone": "yellow", "t0": r(a, 51.0), "dur": 3.4}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 6 a verifier 54.8-63.2
a, b = 54.8, 63.2
S.append(sh(a, b, [
  EARTH, SUN,
  {"type": "stamp", "text": "À VÉRIFIER", "tone": "yellow", "x": .5, "y": .1, "rot": -.05, "size": 90, "t0": .1, "dur": 2.6},
  {"type": "evidence", "src": "media/KSC-20260824-PH-SER02_0001.jpg", "credit": "NASA/Sydney Rohde", "tag": "ROMAN SOUS SA COIFFE · 24 AOÛT 2026", "x": .5, "y": .28, "w": 520, "h": 693, "t0": r(a, 55.6), "dur": 7.0, "zoom": .04},
  {"type": "pill", "text": "MISE EN SERVICE EN COURS", "size": 36, "x": .06, "y": .6, "t0": r(a, 57.8)},
  {"type": "label", "text": "pas encore en pleine opération scientifique", "size": 34, "x": .5, "y": .68, "t0": r(a, 59.2), "dur": 3.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 7 fin 63.2-72.0
a, b = 63.2, 72.4
S.append(sh(a, b, [
  {"type": "planet", "kind": "earth", "seed": 3, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "label", "text": "ce qu'il faut retenir", "size": 52, "x": .5, "y": .1, "tone": "yellow", "t0": r(a, 63.3), "dur": 1.8},
  {"type": "label", "text": "Hubble : de magnifiques photos", "size": 44, "x": .5, "y": .2, "t0": r(a, 64.2), "dur": 2.2},
  {"type": "big", "text": "ROMAN : LA CARTE", "size": 96, "x": .5, "y": .3, "tone": "yellow", "t0": r(a, 66.3), "dur": 3.4},
  {"type": "big", "text": "ABONNE-TOI", "size": 150, "x": .5, "y": .45, "tone": "red", "t0": r(a, 70.3)}],
  {"zoomFrom": 1.1, "zoomTo": 1.0}, trans="fade"))
json.dump({"width": W, "height": H, "fps": 30, "k": 1, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)): assert abs(S[i]["start"] - S[i-1]["end"]) < .02, i
