import json
W, H = 1080, 1920
def sh(a, b, els, cam=None, **kw):
    d = {"start": a, "end": b, "els": els}
    if cam: d["cam"] = cam
    d.update(kw); return d
def r(a, t): return round(t - a, 2)
S = []
CR = "NASA/JPL · Juno"
IO = {"kind": "io", "seed": 6}
BG = {"type": "planet", **IO, "x": 540, "y": 2150, "r": 900, "light": -1.6, "spin": .02}
SUN = {"type": "sun", "x": 90, "y": 1780, "r": 18}
# 1 hook 0-9.7
a, b = 0, 9.7
S.append(sh(a, b, [
  {"type": "planet", **IO, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "astronaut", "x": 300, "y": 950, "s": 150, "vx": 8, "vy": 16, "rot": .3},
  {"type": "title", "text": "IO", "sub": "QU'EST-CE QUI TE TUE EN PREMIER ?", "tx": 80, "ty": 330, "t0": .3, "dur": 2.2},
  {"type": "label", "text": "une lune de Jupiter", "size": 46, "x": .5, "y": .17, "t0": 2.8, "dur": 2.6},
  {"type": "label", "text": "le sol change sous tes yeux", "size": 44, "x": .5, "y": .24, "tone": "yellow", "t0": 6.4, "dur": 3.0}],
  {"zoomFrom": 1, "zoomTo": 1.08}))
# 2 volcans 9.7-23.2
a, b = 9.7, 23.2
S.append(sh(a, b, [
  BG, SUN,
  {"type": "evidence", "src": "media/PIA26484.jpg", "credit": CR, "tag": "IO · JUNOCAM · HÉMISPHÈRE NORD", "x": .5, "y": .24, "w": 940, "h": 607, "t0": r(a, 10.2), "dur": 12.6, "zoom": .05},
  {"type": "label", "text": "le monde le plus volcanique du système solaire", "size": 32, "x": .5, "y": .46, "t0": r(a, 10.4), "dur": 2.6},
  {"type": "counter", "label": "VOLCANS ACTIFS (PLUS DE)", "from": 0, "to": 400, "unit": "", "x": .06, "y": .54, "t0": r(a, 13.0), "t1": 1.6},
  {"type": "pill", "text": "SECOUÉE PAR JUPITER ET SES VOISINES", "size": 34, "x": .06, "y": .66, "t0": r(a, 15.2)},
  {"type": "pill", "text": "CHAUFFAGE DE MARÉE", "size": 40, "x": .06, "y": .74, "tone": "yellow", "t0": r(a, 20.2)}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 3 lave 23.2-33.2
a, b = 23.2, 33.2
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "DANGER 1 · LA LAVE", "tone": "red", "x": .5, "y": .08, "rot": -.05, "size": 78, "t0": .05, "dur": 2.6},
  {"type": "evidence", "src": "media/PIA03885.jpg", "credit": "NASA/JPL · Galileo", "tag": "IO · RÉGION CULANN-TOHIL · GALILEO", "x": .5, "y": .3, "w": 420, "h": 651, "t0": r(a, 24.0), "dur": 9.0, "zoom": .04},
  {"type": "counter", "label": "LAVE (DANS CERTAINS VOLCANS)", "from": 0, "to": 1000, "unit": "°C +", "x": .06, "y": .58, "t0": r(a, 26.4), "t1": 1.4},
  {"type": "counter", "label": "PANACHES (ENV.)", "from": 0, "to": 200, "unit": "km", "x": .06, "y": .7, "t0": r(a, 29.2), "t1": 1.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 4 froid 33.2-42.3
a, b = 33.2, 42.3
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "DANGER 2 · LE FROID", "tone": "red", "x": .5, "y": .1, "rot": -.05, "size": 78, "t0": .05, "dur": 2.6},
  {"type": "counter", "label": "SURFACE MOYENNE (ENV.)", "from": 0, "to": -130, "unit": "°C", "x": .06, "y": .26, "t0": r(a, 35.2), "t1": 1.6},
  {"type": "label", "text": "du feu et de la glace, côte à côte", "size": 40, "x": .5, "y": .42, "tone": "yellow", "t0": r(a, 39.4), "dur": 2.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 5 air 42.3-49.6
a, b = 42.3, 49.6
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "DANGER 3 · L'AIR", "tone": "red", "x": .5, "y": .1, "rot": -.05, "size": 78, "t0": .05, "dur": 2.4},
  {"type": "pill", "text": "ATMOSPHÈRE : DIOXYDE DE SOUFRE", "size": 36, "x": .06, "y": .24, "t0": r(a, 44.2)},
  {"type": "label", "text": "presque rien · tu ne peux pas respirer", "size": 38, "x": .5, "y": .38, "tone": "yellow", "t0": r(a, 46.8), "dur": 2.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 6 radiations 49.6-61.7
a, b = 49.6, 61.7
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "DANGER 4 · JUPITER", "tone": "red", "x": .5, "y": .1, "rot": -.05, "size": 78, "t0": .05, "dur": 2.4},
  {"type": "pill", "text": "UNE DES CEINTURES DE RADIATIONS LES PLUS INTENSES", "size": 28, "x": .06, "y": .24, "t0": r(a, 52.0)},
  {"type": "counter", "label": "DOSE (WIKIPEDIA)", "from": 0, "to": 3600, "unit": "rems / jour env.", "x": .06, "y": .36, "t0": r(a, 56.6), "t1": 1.8},
  {"type": "label", "text": "mortelle en quelques heures", "size": 44, "x": .5, "y": .52, "tone": "yellow", "t0": r(a, 59.9), "dur": 1.8}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 7 verdict 61.7-67.5
a, b = 61.7, 67.5
S.append(sh(a, b, [
  BG, SUN,
  {"type": "big", "text": "VERDICT", "size": 120, "x": .5, "y": .12, "tone": "yellow", "t0": .1, "dur": 2.0},
  {"type": "stamp", "text": "LES RADIATIONS", "tone": "red", "x": .5, "y": .26, "rot": -.06, "size": 90, "t0": r(a, 63.4), "dur": 2.6},
  {"type": "label", "text": "bien avant la lave", "size": 48, "x": .5, "y": .38, "t0": r(a, 64.5), "dur": 1.6},
  {"type": "label", "text": "sans que tu les voies", "size": 46, "x": .5, "y": .46, "tone": "yellow", "t0": r(a, 65.6), "dur": 1.8}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 8 a verifier 67.5-73.4
a, b = 67.5, 73.4
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "À VÉRIFIER", "tone": "yellow", "x": .5, "y": .1, "rot": -.05, "size": 90, "t0": .1, "dur": 2.6},
  {"type": "pill", "text": "CHIFFRE DE RADIATION : UNE SEULE SOURCE", "size": 30, "x": .06, "y": .24, "t0": r(a, 69.2)},
  {"type": "pill", "text": "HAUTEUR DES PANACHES : VARIABLE", "size": 34, "x": .06, "y": .32, "t0": r(a, 71.2)}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 9 fin 73.4-80.9
a, b = 73.4, 80.9
S.append(sh(a, b, [
  {"type": "planet", **IO, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "label", "text": "ce qu'il faut retenir", "size": 52, "x": .5, "y": .1, "tone": "yellow", "t0": r(a, 73.5), "dur": 1.8},
  {"type": "big", "text": "LE PLUS GRAND DANGER", "size": 84, "x": .5, "y": .2, "tone": "yellow", "t0": r(a, 74.6), "dur": 2.4},
  {"type": "big", "text": "EST INVISIBLE", "size": 96, "x": .5, "y": .28, "tone": "yellow", "t0": r(a, 75.6), "dur": 1.8},
  {"type": "big", "text": "ABONNE-TOI", "size": 150, "x": .5, "y": .44, "tone": "red", "t0": r(a, 79.0)}],
  {"zoomFrom": 1.1, "zoomTo": 1.0}, trans="fade"))
json.dump({"width": W, "height": H, "fps": 30, "k": 1, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)): assert abs(S[i]["start"] - S[i-1]["end"]) < .02, i
