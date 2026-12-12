import json
W, H = 1080, 1920
def sh(a, b, els, cam=None, **kw):
    d = {"start": a, "end": b, "els": els}
    if cam: d["cam"] = cam
    d.update(kw); return d
def r(a, t): return round(t - a, 2)
S = []
TI = {"kind": "earth", "seed": 3}
BG = {"type": "planet", **TI, "x": 540, "y": 2250, "r": 700, "light": -1.6, "spin": .02}
SUN = {"type": "sun", "x": 90, "y": 1780, "r": 18}
Z = {"zoomFrom": 1.0, "zoomTo": 1.05}
a, b = 0, 8.3
S.append(sh(a, b, [
  {"type": "planet", **TI, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "astronaut", "x": 300, "y": 950, "s": 150, "vx": 8, "vy": 16, "rot": .3},
  {"type": "title", "text": "VOYAGER 1", "sub": "SILENCE RADIO : 4 SEMAINES", "tx": 80, "ty": 330, "t0": .3, "dur": 2.2},
  {"type": "label", "text": "elle vient de reprendre contact", "size": 40, "x": .5, "y": .17, "t0": 3.0, "dur": 2.4},
  {"type": "counter", "label": "DISTANCE (ENV.)", "from": 0, "to": 25, "unit": "milliards km", "x": .06, "y": .26, "t0": 5.0, "t1": 1.8}],
  {"zoomFrom": 1, "zoomTo": 1.08}))
a, b = 8.3, 15.3
S.append(sh(a, b, [BG, SUN,
  {"type": "big", "text": "LANCÉE EN 1977", "size": 90, "x": .5, "y": .07, "tone": "yellow", "t0": .3, "dur": 2.6},
  {"type": "evidence", "src": "media/PIA21741.jpg", "credit": "NASA/JPL", "tag": "LE DISQUE D'OR · PRÉPARATION · 1977", "x": .5, "y": .3, "w": 540, "h": 684, "t0": r(a, 9.0), "dur": 6.0, "zoom": .04},
  {"type": "pill", "text": "OBJET HUMAIN LE PLUS ÉLOIGNÉ", "size": 34, "x": .06, "y": .56, "t0": r(a, 12.6)}], Z))
a, b = 15.3, 27.8
S.append(sh(a, b, [BG, SUN,
  {"type": "big", "text": "18 NOV. 2026", "size": 90, "x": .5, "y": .07, "tone": "yellow", "t0": .3, "dur": 2.6},
  {"type": "evidence", "src": "media/NHQ202611170013.jpg", "credit": "NASA/Bill Ingalls", "tag": "EMPIRE STATE BUILDING EN OR · 17 NOV. 2026", "x": .5, "y": .22, "w": 860, "h": 531, "t0": r(a, 16.0), "dur": 11.5, "zoom": .04},
  {"type": "pill", "text": "1 JOURNÉE-LUMIÈRE", "size": 38, "x": .06, "y": .42, "t0": r(a, 18.6)},
  {"type": "counter", "label": "DISTANCE (ENV.)", "from": 0, "to": 25.9, "unit": "milliards km", "decimals": 1, "x": .06, "y": .52, "t0": r(a, 20.2), "t1": 2.0},
  {"type": "counter", "label": "SIGNAL, ALLER SIMPLE", "from": 0, "to": 24, "unit": "h et plus", "x": .06, "y": .64, "t0": r(a, 24.0), "t1": 1.6}], Z))
a, b = 27.8, 38.8
S.append(sh(a, b, [BG, SUN,
  {"type": "stamp", "text": "14 NOV. · PLUS RIEN", "tone": "red", "x": .5, "y": .1, "rot": -.05, "size": 78, "t0": r(a, 28.2), "dur": 3.0},
  {"type": "label", "text": "données scientifiques et d'ingénierie : coupées", "size": 32, "x": .5, "y": .22, "t0": r(a, 30.4), "dur": 3.4},
  {"type": "label", "text": "mais la porteuse, elle, continue", "size": 40, "x": .5, "y": .34, "tone": "green", "t0": r(a, 34.4), "dur": 4.0}], Z))
a, b = 38.8, 50.7
S.append(sh(a, b, [BG, SUN,
  {"type": "big", "text": "8 DÉCEMBRE", "size": 100, "x": .5, "y": .1, "tone": "green", "t0": r(a, 39.0), "dur": 2.6},
  {"type": "counter", "label": "SILENCE (ENV.)", "from": 0, "to": 4, "unit": "semaines", "x": .06, "y": .24, "t0": r(a, 40.0), "t1": 1.4},
  {"type": "pill", "text": "DONNÉES D'INGÉNIERIE DE RETOUR", "size": 34, "x": .06, "y": .36, "t0": r(a, 41.8)},
  {"type": "label", "text": "d'après les médias : un ordinateur de bord redémarré", "size": 30, "x": .5, "y": .48, "tone": "yellow", "t0": r(a, 44.0), "dur": 3.6},
  {"type": "label", "text": "le sous-système de données de vol", "size": 38, "x": .5, "y": .56, "t0": r(a, 47.2), "dur": 3.0}], Z))
a, b = 50.7, 58.4
S.append(sh(a, b, [BG, SUN,
  {"type": "label", "text": "pas la première panne", "size": 50, "x": .5, "y": .1, "t0": r(a, 51.0), "dur": 2.6},
  {"type": "big", "text": "2024", "size": 120, "x": .5, "y": .22, "tone": "yellow", "t0": r(a, 54.8), "dur": 3.4},
  {"type": "counter", "label": "DONNÉES INUTILISABLES", "from": 0, "to": 5, "unit": "mois", "x": .06, "y": .36, "t0": r(a, 56.0), "t1": 1.2}], Z))
a, b = 58.4, 69.0
S.append(sh(a, b, [BG, SUN,
  {"type": "stamp", "text": "À VÉRIFIER", "tone": "yellow", "x": .5, "y": .1, "rot": -.05, "size": 90, "t0": r(a, 58.6), "dur": 3.0},
  {"type": "label", "text": "l'origine de la panne vient de la presse", "size": 34, "x": .5, "y": .24, "t0": r(a, 61.0), "dur": 3.0},
  {"type": "label", "text": "pas d'un communiqué NASA que j'ai pu lire", "size": 32, "x": .5, "y": .31, "tone": "yellow", "t0": r(a, 63.4), "dur": 2.4},
  {"type": "label", "text": "la plupart des instruments sont éteints", "size": 34, "x": .5, "y": .42, "t0": r(a, 65.9), "dur": 3.0}], Z))
a, b = 69.0, 79.28
S.append(sh(a, b, [
  {"type": "planet", **TI, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "label", "text": "ce qu'il faut retenir", "size": 52, "x": .5, "y": .1, "tone": "yellow", "t0": r(a, 69.1), "dur": 1.8},
  {"type": "big", "text": "PRESQUE 50 ANS", "size": 90, "x": .5, "y": .2, "tone": "yellow", "t0": r(a, 70.3), "dur": 3.0},
  {"type": "big", "text": "ELLE RÉPOND ENCORE", "size": 70, "x": .5, "y": .28, "tone": "yellow", "t0": r(a, 73.6), "dur": 2.4},
  {"type": "big", "text": "ABONNE-TOI", "size": 150, "x": .5, "y": .44, "tone": "red", "t0": r(a, 76.4)}],
  {"zoomFrom": 1.1, "zoomTo": 1.0}, trans="fade"))
json.dump({"width": W, "height": H, "fps": 30, "k": 1, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)): assert abs(S[i]["start"] - S[i-1]["end"]) < .02, i
