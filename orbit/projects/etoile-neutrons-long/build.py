import json
W, H = 1920, 1080
S = []
class Shot:
    def __init__(self, a, b, cam=None, **kw):
        self.a, self.b = a, b; self.els = []; self.cam = cam or {"zoomFrom": 1.0, "zoomTo": 1.05}; self.kw = kw
    def add(self, t, **e):
        e["t0"] = round(0 if t is None else t - self.a, 2); self.els.append(e); return self
    def world(self, **e): self.els.append(e); return self
    def done(self, last=None):
        d = {"start": round(self.a, 2), "end": round(self.b if last is None else last, 2), "els": self.els, "cam": self.cam}
        d.update(self.kw); S.append(d)
def sh(a, b, tag=None, date=None, **kw):
    s = Shot(a, b, **kw)
    if date: s.add(None, type="big", text=date, size=100, x=.85, y=.12, tone="yellow", dur=round(b - a, 2))
    if tag: s.add(None, type="tag", text=tag, x=.03, y=.05)
    return s
PL = lambda kind, x, y, r, **k: {"type": "planet", "kind": kind, "seed": k.get("seed", 3), "x": x, "y": y, "r": r, "light": k.get("light", -1.6), "spin": k.get("spin", .01)}
def ev(s, t, src, credit, tag, x, y, w, h, dur, zoom=.05):
    s.add(t, type="evidence", src="media/" + src, credit=credit, tag=tag, x=x, y=y, w=w, h=h, dur=dur, zoom=zoom)
def ctr(s, t, label, to, unit, y, frm=0, dec=0, t1=1.2, x=.04):
    s.add(t, type="counter", label=label, **{"from": frm, "to": to, "unit": unit, "x": x, "y": y, "t1": t1, "decimals": dec})
def pill(s, t, text, y, tone=None, x=.04, size=38):
    kw = {"tone": "red"} if tone else {}
    s.add(t, type="pill", text=text, size=size, x=x, y=y, **kw)
def lab(s, t, text, y, x=.4, size=48, tone=None, dur=3):
    kw = {"tone": tone} if tone else {}
    s.add(t, type="label", text=text, size=size, x=x, y=y, dur=dur, **kw)
def stp(s, t, text, x, y, size=70, tone=None, rot=-.06, dur=3):
    kw = {"tone": tone} if tone else {}
    s.add(t, type="stamp", text=text, x=x, y=y, size=size, rot=rot, dur=dur, **kw)
EARTH = lambda x, y, r: PL("earth", x, y, r, seed=2, light=2.6, spin=.03)
NS = lambda x, y, r=26: {"type": "sun", "x": x, "y": y, "r": r}
SUN = lambda x, y, r: {"type": "sun", "x": x, "y": y, "r": r}
AST = lambda x, y, s=70, **k: {"type": "astronaut", "x": x, "y": y, "s": s, **k}
NASA_C = "NASA"
# 1 hook
s = sh(0, 15.5, cam={"zoomFrom": 1, "zoomTo": 1.1, "fx": .65}); s.world(**NS(1350, 540, 34)); s.world(**AST(600, 700, 70, vx=12, rot=.3))
s.add(.3, type="title", text="ÉTOILE À NEUTRONS", sub="QU'EST-CE QUI TE TUE EN PREMIER ?", dur=3.2)
lab(s, .6, "plus petite qu'une ville, plus lourde que le Soleil", .9, .5, 44, dur=2.6)
stp(s, 4.9, "FAUX", .35, .25, 150, dur=1.8); lab(s, 5.6, "ça existe · on en connaît des milliers", .55, .35, 44, "yellow", 3.6)
s.add(9.7, type="big", text="LE PLUS EXTRÊME DE L'UNIVERS ?", size=70, x=.4, y=.78, tone="yellow", dur=5.5); s.done()
# 2 promesse
s = sh(15.5, 40.0); s.world(**NS(1600, 600, 34))
lab(s, 15.7, "SI TU T'APPROCHAIS D'UNE ÉTOILE À NEUTRONS…", .08, .4, 44, "yellow", 5.5)
s.add(24.2, type="options", title="TU CROISERAS", sc=1.4, x=.04, y=.25, items=[{"text": "UNE DENSITÉ ABSURDE", "at": 25.0 - 24.2}, {"text": "UNE GRAVITÉ ÉCRASANTE", "at": 27.0 - 24.2}, {"text": "UN PHARE COSMIQUE", "at": 29.0 - 24.2}, {"text": "UN CHAMP MAGNÉTIQUE MONSTRUEUX", "at": 31.4 - 24.2}, {"text": "UNE COLLISION QUI FABRIQUE DE L'OR", "at": 33.0 - 24.2}], dur=15.5)
lab(s, 34.6, "ET À LA FIN : DE QUOI EST FAIT SON CŒUR ?", .93, .4, 38, "yellow", 4.8); s.done()
# 3 regle
s = sh(40.0, 48.1); s.world(**NS(1600, 600, 34))
lab(s, 40.1, "UNE RÈGLE À RETENIR", .12, .4, 58, "yellow", 8)
s.add(42.4, type="big", text="PLUS ON COMPRIME LA MATIÈRE", size=80, x=.4, y=.4, dur=5.6); s.add(44.0, type="big", text="PLUS LES CHIFFRES DEVIENNENT ABSURDES", size=70, x=.4, y=.58, tone="yellow", dur=4); s.done()
# 4 origine
s = sh(48.1, 76.0, tag="ORIGINE"); s.world(**NS(1700, 950, 30))
lab(s, 48.3, "D'OÙ VIENT UNE ÉTOILE À NEUTRONS ?", .08, .4, 44, "yellow", 2.4); lab(s, 50.6, "D'UNE ÉTOILE MASSIVE QUI MEURT", .18, .3, 42, dur=2.6)
ev(s, 52.5, "GSFC_20171208_Archive_e000273.jpg", "NASA/ESA · Hubble", "NÉBULEUSE DU CRABE · RESTE D'UNE SUPERNOVA (HUBBLE)", .64, .5, 700, 685, 22.5, .04)
pill(s, 52.8, "PLUS DE CARBURANT : LE CŒUR S'EFFONDRE", .3, size=36); pill(s, 56.4, "LE RESTE EXPLOSE : SUPERNOVA", .4, "r", size=36)
s.add(59.3, type="big", text="POURQUOI « NEUTRONS » ?", size=60, x=.35, y=.55, tone="yellow", dur=3); lab(s, 61.0, "LA MATIÈRE CHANGE DE NATURE", .65, .3, 38, dur=3); lab(s, 64.4, "L'ÉTOILE DEVIENT UN AMAS DE NEUTRONS", .73, .3, 38, dur=4)
ctr(s, 69.7, "MASSE (NASA)", 2, "× le Soleil max.", .86, t1=1.2, x=.04); s.done()
# 5 taille
s = sh(76.0, 116.4, date="LA TAILLE", tag="NICER"); s.world(**NS(1700, 950, 30))
lab(s, 76.2, "ET LA TAILLE, ON LA MESURE", .08, .4, 44, "yellow", 2)
ev(s, 78.2, "iss072e371305.jpg", "NASA/JSC", "NICER · TÉLESCOPE X · STATION SPATIALE INTERNATIONALE", .62, .5, 900, 506, 22.0, .05)
pill(s, 79.5, "PULSAR J0030 (+0451)", .2, size=38); ctr(s, 84.7, "RAYON (NICER)", 13, "km", .35, t1=1.2); ctr(s, 88.8, "DIAMÈTRE", 25, "km", .5, t1=1.2)
ctr(s, 91.1, "DIAMÈTRE DU SOLEIL", 1400000, "km", .65, t1=1.8); pill(s, 95.3, "SELON LES ANALYSES : 12 À 13 KM DE RAYON", .82, "r", size=34)
s.add(101.8, type="big", text="NICER A MIEUX FAIT", size=80, x=.4, y=.2, tone="yellow", dur=3.4); lab(s, 103.3, "UNE PREMIÈRE CARTE DE SURFACE", .35, .35, 44, "yellow", 4.5)
lab(s, 108.9, "PLUS SEULEMENT UN POINT LUMINEUX", .5, .35, 38, dur=3); s.add(112.1, type="big", text="UN MONDE DE 25 KM", size=90, x=.4, y=.7, tone="yellow", dur=4); s.done()
# 6 densite
s = sh(116.4, 137.0, date="LA DENSITÉ", tag="DENSITÉ"); s.world(**NS(1500, 600, 40))
lab(s, 116.6, "QUELLE DENSITÉ ?", .1, .4, 54, "yellow", 2.4); lab(s, 119.5, "L'EXEMPLE DE LA NASA", .22, .35, 40, dur=2)
ctr(s, 121.1, "UN SEUL SUCRE · SUR TERRE", 1000, "milliards de kg", .35, t1=2.4); stp(s, 126.3, "COMME UNE MONTAGNE", .35, .65, 70, "yellow", -.05, 3)
pill(s, 128.7, "CROÛTE : ≈ 10 CM D'ÉPAISSEUR", .8, size=36); pill(s, 132.2, "DENSITÉ COMPARABLE AU DIAMANT (CHANDRA)", .88, "r", size=34); s.done()
# 7 gravite
s = sh(137.0, 194.6, date="DANGER 1", tag="GRAVITÉ"); s.world(**NS(1700, 700, 36)); s.world(**AST(1500, 400, 60, vx=-8, vy=18, rot=.3))
lab(s, 137.2, "MAINTENANT, TU T'APPROCHES", .08, .4, 44, dur=2.8); stp(s, 143.7, "LA GRAVITÉ", .3, .18, 80, "red", -.05, 2.8)
ctr(s, 144.9, "GRAVITÉ DE SURFACE (NASA)", 200, "milliards × la Terre", .32, t1=1.8); lab(s, 152.5, "À CÔTÉ, JUPITER : UNE CARESSE", .48, .3, 40, dur=3)
s.add(158.4, type="big", text="VITESSE DE LIBÉRATION", size=60, x=.35, y=.6, dur=5); pill(s, 158.4, "PLUS DE LA MOITIÉ DE LA VITESSE DE LA LUMIÈRE", .7, "r", size=34)
ctr(s, 165.5, "TERRE", 11, "km/s", .8, t1=.8); ctr(s, 169.8, "ÉTOILE À NEUTRONS", 150000, "km/s", .8, t1=1.2, x=.35)
stp(s, 174.6, "TU SERAIS APLATI", .35, .3, 70, "red", -.05, 3.5); lab(s, 181.1, "LES FORCES DE MARÉE : PIEDS ≠ TÊTE", .5, .35, 38, "yellow", 4.5); pill(s, 187.6, "GIGANTESQUE SUR 2 MÈTRES", .65, "r", size=38); stp(s, 192.1, "PLUS RIEN D'HUMAIN", .3, .85, 50, "yellow", -.04, 2.3); s.done()
# 8 phare
s = sh(194.6, 211.3, date="DANGER 2", tag="PHARE"); s.world(**NS(1450, 560, 30))
stp(s, 194.7, "LE PHARE", .3, .15, 90, "yellow", -.04, 2.6); lab(s, 196.5, "ELLES TOURNENT À TOUTE VITESSE", .3, .35, 42, dur=3.6)
lab(s, 200.9, "UN FAISCEAU BALAIE L'ESPACE", .4, .35, 42, "yellow", 3.6)
ev(s, 205.0, "PIA23863.jpg", "NASA/JPL-Caltech · illustration", "ILLUSTRATION · TYPES D'ÉTOILES À NEUTRONS", .66, .6, 800, 450, 6.0, .04)
lab(s, 205.0, "UNE IMPULSION SUR TERRE", .5, .22, 38, dur=2.6); stp(s, 208.4, "UN PULSAR", .25, .8, 80, "yellow", -.05, 2.9); s.done()
# 9 Bell Burnell
s = sh(211.3, 247.4, date="1967", tag="BELL BURNELL"); s.world(**NS(1700, 900, 30))
lab(s, 211.5, "JOCELYN BELL BURNELL · CAMBRIDGE", .08, .4, 42, "yellow", 5)
pill(s, 217.0, "SIGNAL RADIO TRÈS RÉGULIER", .2, size=38); ctr(s, 218.2, "PÉRIODE ≈", 1.3, "s", .3, dec=1, t1=1.0)
pill(s, 223.3, "ANTONY HEWISH L'APPELLE « LGM-1 »", .45, size=36); lab(s, 226.4, "LITTLE GREEN MEN", .55, .35, 44, "yellow", 4)
stp(s, 231.5, "PAS D'EXTRATERRESTRES", .3, .75, 56, "red", -.05, 3.2); pill(s, 235.7, "PUBLIÉ DANS NATURE · FÉVRIER 1968", .65, "r", size=34)
pill(s, 239.9, "NOBEL 1974 : HEWISH ET RYLE", .73, size=34); stp(s, 244.4, "PAS ELLE", .3, .85, 80, "red", -.05, 2.8); s.done()
# 10 plus rapide
s = sh(247.4, 278.0, date="RECORD", tag="PSR J1748-2446AD"); s.world(**NS(1450, 560, 30))
lab(s, 247.6, "LE PULSAR LE PLUS RAPIDE CONNU", .08, .4, 42, "yellow", 3.8); pill(s, 250.5, "PSR J1748-2446AD", .2, size=40)
ctr(s, 255.1, "TOURS PAR MINUTE (NASA)", 43000, "", .35, t1=1.8); ctr(s, 259.0, "TOURS PAR SECONDE", 700, "+", .5, t1=1.4)
lab(s, 261.1, "PLUS GRAND QU'UNE VILLE… PLUS RAPIDE QU'UN MIXEUR", .68, .35, 34, "yellow", 4)
lab(s, 265.4, "DES HORLOGES D'UNE RÉGULARITÉ EXTRAORDINAIRE", .78, .35, 34, dur=4); lab(s, 269.0, "UN RETARD : QUELQUE CHOSE A PERTURBÉ LE TRAJET", .86, .35, 32, dur=4.4)
lab(s, 274.1, "UN OUTIL DE MESURE POUR LES ASTRONOMES", .94, .35, 34, dur=3.6); s.done()
# 11 magnetar
s = sh(278.0, 315.5, date="DANGER 3", tag="MAGNÉTAR"); s.world(**NS(1600, 650, 34))
stp(s, 278.1, "LE CHAMP MAGNÉTIQUE", .3, .13, 60, "red", -.04, 2.6)
pill(s, 281.1, "ORDINAIRE : DES MILLIARDS DE FOIS LA TERRE, VOIRE PLUS", .3, size=34)
s.add(290.7, type="big", text="LES MAGNÉTARS", size=90, x=.4, y=.45, tone="yellow", dur=4.4)
ev(s, 293.3, "PIA23863.jpg", "NASA/JPL-Caltech · illustration", "ILLUSTRATION · MAGNÉTAR ET PULSAR", .66, .6, 800, 450, 10.5, .04)
pill(s, 293.3, "≈ 1000 × UN PULSAR ORDINAIRE (NASA)", .62, "r", size=34); ctr(s, 298.8, "CHANDRA : × LE CHAMP TERRESTRE", 1000000, "milliards", .8, t1=2.0)
lab(s, 304.4, "UN CHAMP QUI N'EST PAS STABLE", .12, .3, 40, dur=3.2); pill(s, 306.6, "LA CROÛTE SE FISSURE", .3, "r", size=40); stp(s, 312.9, "UN SÉISME STELLAIRE", .35, .75, 60, "red", -.05, 2.6); s.done()
# 12 SGR 1806-20
s = sh(315.5, 356.0, date="27 DÉC. 2004", tag="SGR 1806-20"); s.world(**NS(1650, 800, 34))
lab(s, 315.7, "UN CAS RESTÉ CÉLÈBRE", .08, .4, 44, "yellow", 1.4); pill(s, 317.4, "MAGNÉTAR SGR 1806-20", .2, "r", size=40)
lab(s, 322.0, "UNE EXPLOSION DE RAYONS GAMMA", .3, .35, 42, dur=4.4); ctr(s, 327.3, "ÉNERGIE VS LES 2 AUTRES SURSAUTS GÉANTS", 100, "×", .45, t1=1.4)
ctr(s, 334.4, "PREMIER PIC", 1.5, "s", .6, dec=1, t1=1.0); ctr(s, 336.5, "TRAÎNE", 300, "s", .72, t1=1.2); pill(s, 338.8, "PULSATION : 1 TOUTES LES 7,5 S", .84, size=34)
stp(s, 341.9, "DES DIZAINES DE SATELLITES", .3, .3, 50, "yellow", -.04, 3.8); lab(s, 342.8, "DONT MARS ODYSSEY (NASA)", .38, .3, 36, dur=3); lab(s, 346.5, "SIGNAL RESSENTI PARTOUT DANS LE SYSTÈME SOLAIRE", .93, .4, 34, dur=6); s.done()
# 13 jeu
s = sh(356.0, 392.0); s.world(**NS(1650, 700, 36)); s.world(**AST(500, 800, 70, vx=10, rot=.3))
lab(s, 356.1, "LE JEU DE LA SURVIE", .06, .4, 56, "yellow", 3)
s.add(360.3, type="options", title="QUEL EST TON MEILLEUR CHOIX ?", sc=1.4, x=.04, y=.3, items=[{"text": "ATTERRIR À LA SURFACE  →  APLATI", "at": 361.6 - 360.3}, {"text": "VAISSEAU TRÈS SOLIDE  →  PIRE ENCORE", "at": 365.0 - 360.3}, {"text": "OBSERVER À DISTANCE  →  SEUL CHOIX VIVANT", "at": 372.7 - 360.3}], dur=19.5)
stp(s, 377.5, "OBSERVER", .72, .35, 80, "green", -.05, 3.5)
lab(s, 381.0, "X · GAMMA · RADIO · ONDES GRAVITATIONNELLES", .88, .4, 36, "yellow", 6); lab(s, 387.6, "AUCUNE SONDE N'EST ALLÉE PRÈS D'UNE ÉTOILE À NEUTRONS", .94, .4, 32, dur=4.4); s.done()
# 14 verdict
s = sh(392.0, 402.8); s.world(**NS(1650, 700, 36))
s.add(392.2, type="big", text="VERDICT", size=110, x=.4, y=.22, tone="yellow", dur=3); lab(s, 395.3, "PLUSIEURS FAÇONS À LA FOIS", .4, .4, 44, dur=2.6)
pill(s, 397.6, "PULSAR ORDINAIRE : LA GRAVITÉ", .55, size=40); pill(s, 399.7, "MAGNÉTAR : CHAMP MAGNÉTIQUE ET ÉRUPTIONS", .65, "r", size=38); s.done()
# 15 GW170817
s = sh(402.8, 452.9, date="17 AOÛT 2017", tag="KILONOVA"); s.world(**NS(1750, 950, 30))
lab(s, 402.9, "ELLES NE FONT PAS QUE TUER : ELLES CRÉENT", .08, .4, 40, "yellow", 4.2)
pill(s, 405.9, "LIGO : ONDES GRAVITATIONNELLES DE 2 ÉTOILES QUI FUSIONNENT", .2, size=34); ctr(s, 412.9, "FERMI : IMPULSION GAMMA, EN SECONDES", 2, "", .33, t1=.8)
ev(s, 414.5, "PIA21910.jpg", "NASA/JPL-Caltech · Spitzer", "GW170817 · FUSION D'ÉTOILES À NEUTRONS · SPITZER", .64, .55, 1000, 351, 12.5, .04)
pill(s, 419.4, "GALAXIE NGC 4993", .5, size=36); ctr(s, 421.0, "DISTANCE", 130, "millions d'a.l.", .6, t1=1.4)
lab(s, 428.2, "HUBBLE ET CHANDRA SUIVENT LA LUEUR", .15, .35, 38, dur=4.2); stp(s, 432.9, "UNE KILONOVA", .3, .3, 70, "yellow", -.05, 2.6)
lab(s, 435.5, "SOURCE D'ÉLÉMENTS LOURDS : PLATINE, OR (NASA)", .5, .35, 36, "yellow", 6.4); pill(s, 442.8, "COMBIEN D'OR ? LES ESTIMATIONS VARIENT BEAUCOUP", .76, "r", size=34)
s.add(447.8, type="big", text="L'OR DE TA BAGUE VIENT PEUT-ÊTRE D'UNE COLLISION", size=48, x=.5, y=.85, tone="yellow", dur=5); s.done()
# 16 inconnues
s = sh(452.9, 490.8); s.world(**NS(1650, 700, 36))
lab(s, 453.0, "CE QU'ON IGNORE ENCORE", .08, .4, 54, "yellow", 2.4)
s.add(455.1, type="options", title="2 INCONNUES", sc=1.4, x=.04, y=.22, items=[{"text": "DE QUOI EST FAIT LE CŒUR ? (NICER TESTE LES MODÈLES)", "at": 0.3}, {"text": "JUSQU'OÙ PEUT-ON PESER ?", "at": 465.3 - 455.1}], dur=17)
pill(s, 467.8, "LA PLUS LOURDE : PSR J0952-0607", .6, size=38); ctr(s, 474.2, "MASSE ≈", 2.35, "× le Soleil", .72, dec=2, t1=1.2); pill(s, 477.3, "MARGE D'ERREUR ASSEZ GRANDE", .85, "r", size=34)
lab(s, 482.9, "AU-DELÀ : TROU NOIR", .4, .4, 44, dur=3.4); s.add(486.9, type="big", text="OÙ EST LA LIMITE ? PERSONNE NE LE SAIT", size=50, x=.5, y=.93, tone="yellow", dur=3.8); s.done()
# 17 recap
s = sh(490.8, 515.6); s.world(**NS(1650, 700, 36))
lab(s, 490.9, "LE RÉCAPITULATIF", .06, .4, 54, "yellow", 1.8)
rows = [(492.7, "≈ 25 KM DE DIAMÈTRE", None), (495.9, "UN SUCRE : 1 000 MILLIARDS DE KG", "r"), (499.6, "GRAVITÉ : ≈ 200 MILLIARDS × LA TERRE", None), (503.3, "VITESSE DE LIBÉRATION > ½ c", "r"), (506.8, "PULSARS : DES CENTAINES DE TOURS/S", None), (509.8, "MAGNÉTARS : CHAMP INIMAGINABLE", "r"), (512.7, "COLLISIONS : DE L'OR", None)]
for i, (t, txt, tone) in enumerate(rows): pill(s, t, txt, .16 + i * .1, tone, size=40)
s.done()
# 18 regle
s = sh(515.6, 531.8); s.world(**NS(1650, 700, 36)); s.world(**SUN(560, 800, 90))
lab(s, 515.8, "LA RÈGLE DU DÉBUT", .06, .4, 56, "yellow", 2)
s.add(517.8, type="big", text="PLUS ON COMPRIME, PLUS C'EST ABSURDE", size=64, x=.4, y=.25, dur=4); lab(s, 521.8, "LE SOLEIL COMPRIMÉ EN UNE VILLE", .45, .4, 44, dur=4.4)
lab(s, 526.6, "ENCORE PLUS COMPRIMÉ : UN TROU NOIR", .6, .4, 44, "yellow", 4); s.done()
# 19 verite
s = sh(531.8, 544.6); s.world(**NS(1450, 560, 34)); s.world(**AST(700, 800, 70, vx=-10, rot=.3))
s.add(532.9, type="big", text="UN CADAVRE D'ÉTOILE", size=80, x=.4, y=.25, dur=4.2); lab(s, 537.7, "ET UN LABORATOIRE NATUREL", .4, .4, 48, "yellow", 3.4)
lab(s, 539.8, "LA PHYSIQUE POUSSÉE PLUS LOIN QU'AUCUN ACCÉLÉRATEUR", .55, .4, 34, dur=4.6); s.done()
# 20 fin
last = 558.0 + 0.8
s = sh(544.6, 554.4, cam={"zoomFrom": 1.1, "zoomTo": 1.0}); s.world(**NS(1450, 560, 34))
lab(s, 544.8, "pulsar, magnétar ou collision ?", .1, .4, 56, "yellow", 8); lab(s, 553.0, "dis-le en commentaire", .9, .4, 56, dur=1.4); s.done()
s = sh(554.4, 558.0, cam={"zoomFrom": 1.0, "zoomTo": 1.04}, trans="fade"); s.world(**NS(960, 960, 40))
s.add(554.4, type="endcard", text="MERCI D'AVOIR REGARDÉ", ask="PULSAR, MAGNÉTAR OU COLLISION ?"); s.done(last)
json.dump({"width": W, "height": H, "fps": 30, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)):
    assert abs(S[i]["start"] - S[i-1]["end"]) < .02, (i, S[i-1]["end"], S[i]["start"])
