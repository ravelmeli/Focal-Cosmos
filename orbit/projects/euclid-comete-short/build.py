import json
W, H = 1080, 1920
def sh(a, b, els, cam=None, **kw):
    d = {"start": a, "end": b, "els": els}
    if cam: d["cam"] = cam
    d.update(kw); return d
def r(a, t): return round(t - a, 2)
S = []
JUP = {"type": "planet", "kind": "jupiter", "seed": 2, "x": 540, "y": 2150, "r": 900, "light": -1.6, "spin": .02}
SAT = {"type": "planet", "kind": "saturn", "seed": 2, "x": 540, "y": 2150, "r": 900, "light": -1.6, "spin": .02}
SUN = {"type": "sun", "x": 90, "y": 1780, "r": 18}
# 1 hook 0-5.9
a, b = 0, 5.9
S.append(sh(a, b, [
  {"type": "planet", "kind": "saturn", "seed": 2, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "astronaut", "x": 300, "y": 950, "s": 150, "vx": 8, "vy": 16, "rot": .3},
  {"type": "title", "text": "EUCLID", "sub": "LA COMÈTE QUE PERSONNE NE CHERCHAIT", "tx": 80, "ty": 330, "t0": .3, "dur": 2.2},
  {"type": "label", "text": "un télescope à matière noire", "size": 42, "x": .5, "y": .17, "t0": 2.7, "dur": 1.6},
  {"type": "label", "text": "trouve une comète", "size": 46, "x": .5, "y": .24, "tone": "yellow", "t0": 4.1, "dur": 1.7}],
  {"zoomFrom": 1, "zoomTo": 1.08}))
# 2 Euclid 5.9-16.7
a, b = 5.9, 16.7
S.append(sh(a, b, [
  JUP, SUN,
  {"type": "big", "text": "EUCLID · ESA", "size": 96, "x": .5, "y": .12, "tone": "yellow", "t0": r(a, 6.1), "dur": 3.4},
  {"type": "pill", "text": "DES MILLIARDS DE GALAXIES", "size": 36, "x": .06, "y": .24, "t0": r(a, 10.2)},
  {"type": "pill", "text": "MATIÈRE NOIRE · ÉNERGIE NOIRE", "size": 36, "x": .06, "y": .32, "t0": r(a, 12.4)},
  {"type": "label", "text": "pas chasser les comètes", "size": 48, "x": .5, "y": .46, "tone": "yellow", "t0": r(a, 15.1), "dur": 1.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 3 septembre 16.7-27.2
a, b = 16.7, 27.2
S.append(sh(a, b, [
  JUP, SUN,
  {"type": "label", "text": "septembre 2026", "size": 48, "x": .5, "y": .1, "t0": r(a, 17.2), "dur": 2.6},
  {"type": "pill", "text": "UN OBJET QUI BOUGE", "size": 38, "x": .06, "y": .2, "t0": r(a, 18.6)},
  {"type": "counter", "label": "IMAGES DU 16 AU 24 SEPT.", "from": 0, "to": 16, "unit": "poses", "x": .06, "y": .3, "t0": r(a, 20.9), "t1": 1.2},
  {"type": "big", "text": "20 SEPT.", "size": 110, "x": .5, "y": .46, "tone": "yellow", "t0": r(a, 23.6), "dur": 2.6},
  {"type": "label", "text": "un point lumineux glisse", "size": 42, "x": .5, "y": .54, "t0": r(a, 25.0), "dur": 2.0}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 4 Pontinen 27.2-41.0
a, b = 27.2, 41.0
S.append(sh(a, b, [
  SAT, SUN,
  {"type": "label", "text": "un doctorant finlandais", "size": 44, "x": .5, "y": .1, "t0": r(a, 27.6), "dur": 3.0},
  {"type": "big", "text": "MIKKO PÖNTINEN", "size": 84, "x": .5, "y": .2, "tone": "yellow", "t0": r(a, 29.2), "dur": 3.4},
  {"type": "pill", "text": "UNIVERSITÉ D'HELSINKI", "size": 36, "x": .06, "y": .3, "t0": r(a, 30.4)},
  {"type": "pill", "text": "SON LOGICIEL DÉTECTE LE MOUVEMENT", "size": 34, "x": .06, "y": .38, "t0": r(a, 32.6)},
  {"type": "label", "text": "il vérifie les catalogues", "size": 42, "x": .5, "y": .52, "t0": r(a, 36.6), "dur": 2.4},
  {"type": "label", "text": "rien ne correspond", "size": 50, "x": .5, "y": .6, "tone": "yellow", "t0": r(a, 39.4), "dur": 1.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 5 confirmation 41.0-53.4
a, b = 41.0, 53.4
S.append(sh(a, b, [
  JUP, SUN,
  {"type": "stamp", "text": "CONFIRMÉE", "tone": "green", "x": .5, "y": .08, "rot": -.05, "size": 90, "t0": r(a, 43.0), "dur": 3.0},
  {"type": "big", "text": "8 OCT. 2026", "size": 100, "x": .5, "y": .2, "tone": "yellow", "t0": r(a, 41.4), "dur": 2.6},
  {"type": "label", "text": "Centre des planètes mineures", "size": 38, "x": .5, "y": .28, "t0": r(a, 42.8), "dur": 2.0},
  {"type": "big", "text": "C/2026 S1", "size": 120, "x": .5, "y": .4, "tone": "yellow", "t0": r(a, 46.6), "dur": 4.0},
  {"type": "label", "text": "(Euclid)", "size": 60, "x": .5, "y": .47, "t0": r(a, 49.4), "dur": 1.4},
  {"type": "label", "text": "sa première comète", "size": 48, "x": .5, "y": .56, "tone": "yellow", "t0": r(a, 50.8), "dur": 2.4}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 6 distance 53.4-62.7
a, b = 53.4, 62.7
S.append(sh(a, b, [
  SAT, SUN,
  {"type": "counter", "label": "DISTANCE (ENV.)", "from": 0, "to": 1300, "unit": "millions de km", "x": .06, "y": .14, "t0": r(a, 54.0), "t1": 2.0},
  {"type": "pill", "text": "ENTRE JUPITER ET SATURNE", "size": 36, "x": .06, "y": .28, "t0": r(a, 56.8)},
  {"type": "pill", "text": "ORBITE : DES MILLIERS D'ANNÉES", "size": 36, "x": .06, "y": .36, "t0": r(a, 59.4)},
  {"type": "label", "text": "pour un seul tour", "size": 44, "x": .5, "y": .48, "tone": "yellow", "t0": r(a, 61.0), "dur": 1.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 7 surprenant 62.7-72.3
a, b = 62.7, 72.3
S.append(sh(a, b, [
  JUP, SUN,
  {"type": "stamp", "text": "POURQUOI C'EST SURPRENANT", "tone": "red", "x": .5, "y": .08, "rot": -.05, "size": 58, "t0": .05, "dur": 2.8},
  {"type": "pill", "text": "CHAQUE CIEL VU UNE SEULE FOIS", "size": 34, "x": .06, "y": .22, "t0": r(a, 64.6)},
  {"type": "pill", "text": "ÉVITE LA ZONE DES COMÈTES", "size": 34, "x": .06, "y": .3, "t0": r(a, 67.2)},
  {"type": "label", "text": "il n'était pas fait pour ça", "size": 44, "x": .5, "y": .44, "tone": "yellow", "t0": r(a, 70.5), "dur": 1.8}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 8 a verifier 72.3-79.2
a, b = 72.3, 79.2
S.append(sh(a, b, [
  JUP, SUN,
  {"type": "stamp", "text": "À VÉRIFIER", "tone": "yellow", "x": .5, "y": .1, "rot": -.05, "size": 90, "t0": .1, "dur": 2.6},
  {"type": "pill", "text": "TROP FAIBLE POUR LES AMATEURS", "size": 36, "x": .06, "y": .24, "t0": r(a, 74.0)},
  {"type": "pill", "text": "ORBITE ENCORE AFFINÉE", "size": 36, "x": .06, "y": .32, "t0": r(a, 76.2)}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 9 fin 79.2-87.11
a, b = 79.2, 87.11
S.append(sh(a, b, [
  {"type": "planet", "kind": "saturn", "seed": 2, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "label", "text": "ce qu'il faut retenir", "size": 52, "x": .5, "y": .1, "tone": "yellow", "t0": r(a, 79.3), "dur": 1.8},
  {"type": "big", "text": "REGARDER AILLEURS", "size": 84, "x": .5, "y": .2, "tone": "yellow", "t0": r(a, 80.4), "dur": 2.8},
  {"type": "label", "text": "peut révéler du nouveau", "size": 46, "x": .5, "y": .28, "t0": r(a, 82.4), "dur": 2.4},
  {"type": "big", "text": "ABONNE-TOI", "size": 150, "x": .5, "y": .42, "tone": "red", "t0": r(a, 85.2)}],
  {"zoomFrom": 1.1, "zoomTo": 1.0}, trans="fade"))
json.dump({"width": W, "height": H, "fps": 30, "k": 1, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)): assert abs(S[i]["start"] - S[i-1]["end"]) < .02, i
