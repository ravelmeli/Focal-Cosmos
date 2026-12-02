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
SAT = lambda x, y, r: PL("saturn", x, y, r, seed=4, light=-1.6, spin=.01)
MOON = lambda x, y, r: PL("moon", x, y, r)
C = "NASA/JPL-Caltech/Space Science Institute"
# 1 hook
s = sh(0, 24.2, cam={"zoomFrom": 1, "zoomTo": 1.1, "fx": .65}); s.world(**SAT(1400, 560, 300)); s.world(type="astronaut", x=700, y=700, s=70, vx=12, rot=.3)
s.add(.3, type="title", text="SATURNE", sub="LES 5 MONDES LES PLUS ÉTRANGES", dur=4.2)
stp(s, 2.2, "PAS QUE DES ANNEAUX", .3, .85, 60, "yellow", -.05, 2.4)
ev(s, 5.4, "PIA12570.jpg", C + " · NASA/JPL", "UNE LUNE QUI RESSEMBLE À L'ÉTOILE DE LA MORT", .22, .55, 460, 460, 3.6, .05)
ev(s, 9.4, "PIA14580.jpg", C, "UNE LUNE QUI RESSEMBLE À UNE ÉPONGE", .22, .55, 460, 460, 3.2, .05)
ev(s, 12.8, "PIA12604.jpg", C, "UNE LUNE MOITIÉ NOIRE, MOITIÉ BLANCHE", .22, .55, 460, 460, 3.2, .04)
ev(s, 16.2, "PIA14599.jpg", C, "UNE LUNE QUI CRACHE DE L'EAU", .22, .55, 460, 460, 3.2, .04)
ev(s, 19.6, "PIA18420.jpg", C, "DE LA PLUIE, DES LACS… SANS EAU", .22, .55, 460, 460, 4.4, .04); s.done()
# 2 promesse
s = sh(24.2, 42.9); s.world(**SAT(1550, 600, 280))
lab(s, 24.4, "UN CLASSEMENT · DU MOINS ÉTRANGE AU PLUS ÉTRANGE", .08, .4, 44, "yellow", 6)
s.add(32.4, type="options", title="POUR CHACUN", sc=1.4, x=.04, y=.25, items=[{"text": "CE QUE LES SONDES ONT VRAIMENT VU", "at": 0.6}, {"text": "LES CHIFFRES DE LA NASA ET DE L'ESA", "at": 3.8}, {"text": "ET À LA FIN : UN SECRET POSSIBLE", "at": 7.2}], dur=10.4); s.done()
# 3 regle
s = sh(42.9, 51.2); s.world(**SAT(1550, 600, 280))
lab(s, 43.0, "UNE RÈGLE À RETENIR", .12, .4, 58, "yellow", 8)
s.add(44.2, type="big", text="CE QU'ON VOIT EN SURFACE", size=80, x=.4, y=.4, dur=6.4); s.add(46.6, type="big", text="N'EST PAS CE QU'IL CACHE DESSOUS", size=80, x=.4, y=.58, tone="yellow", dur=4.2); s.done()
# 4 Cassini
s = sh(51.2, 80.6, date="CASSINI", tag="CASSINI"); s.world(**SAT(1600, 600, 260))
lab(s, 51.3, "LA SONDE QUI NOUS A TOUT APPRIS", .08, .4, 48, "yellow", 4.5); pill(s, 53.0, "ARRIVÉE AUTOUR DE SATURNE : 2004", .22, size=38)
ctr(s, 58.3, "ANNÉES DE SURVOL", 13, "", .32, t1=1.2); ev(s, 67.9, "PIA21439.jpg", "NASA/JPL-Caltech · illustration", "ILLUSTRATION · LE GRAND FINAL DE CASSINI", .62, .5, 1000, 422, 12.7, .05)
ctr(s, 67.9, "PLONGÉES ENTRE SATURNE ET LES ANNEAUX", 22, "", .46, t1=1.4); stp(s, 74.5, "15 SEPT. 2017", .25, .75, 56, "red", -.05, 5.0); lab(s, 77.0, "POUR NE PAS POLLUER SES LUNES", .9, .35, 38, dur=3.4); s.done()
# 5 anneaux
s = sh(80.6, 100.6, date="LES ANNEAUX", tag="ANNEAUX"); s.world(**SAT(1600, 600, 260))
ev(s, 80.8, "PIA06193.jpg", C, "SATURNE ET SES ANNEAUX · CASSINI", .6, .5, 1100, 562, 19.5, .04)
lab(s, 81.0, "GLACE D'EAU · POUSSIÈRE · ROCHE", .12, .22, 40, "yellow", 4.5); lab(s, 86.5, "DÉBRIS DE COMÈTES, D'ASTÉROÏDES, DE LUNES BRISÉES (NASA)", .85, .5, 34, dur=6)
lab(s, 94.0, "LE GRAND FINAL A MESURÉ", .12, .22, 40, dur=2.4); pill(s, 95.5, "LA MASSE DES ANNEAUX", .2, size=38); pill(s, 98.0, "LEUR PERTE DE MATIÈRE", .3, "r", size=38); s.done()
# 6 lunes
s = sh(100.6, 127.4, date="LES LUNES"); s.world(**SAT(1650, 600, 240))
lab(s, 100.7, "COMBIEN DE LUNES ?", .1, .4, 56, "yellow", 1.4); ctr(s, 101.9, "ESA", 250, "+ lunes", .28, t1=1.2)
ctr(s, 105.9, "NASA", 274, "lunes", .42, t1=1.2); ctr(s, 109.5, "AGENCE ALLEMANDE (DLR)", 293, "lunes", .56, t1=1.2)
stp(s, 114.8, "PAS UNE ERREUR", .55, .78, 70, "green", -.05, 3.2); lab(s, 118.7, "TON COURS DE SCIENCE EST DÉJÀ PÉRIMÉ", .9, .4, 44, "yellow", 4.6)
s.add(124.0, type="big", text="5 LUNES SORTENT DU LOT", size=80, x=.4, y=.7, dur=3.3); s.done()
# 7 Mimas
s = sh(127.4, 166.9, date="N°5", tag="MIMAS"); s.world(**SAT(1700, 950, 220))
stp(s, 127.5, "N°5 · MIMAS", .3, .12, 70, "yellow", -.04, 3.6); ev(s, 131.6, "PIA12570.jpg", C, "MIMAS · CASSINI", .65, .5, 780, 780, 35.0, .05)
ctr(s, 133.4, "CRATÈRE HERSCHEL", 130, "km", .3, t1=1.4); pill(s, 138.9, "≈ UN TIERS DU DIAMÈTRE DE MIMAS", .42, size=34)
ctr(s, 141.5, "DIAMÈTRE DE MIMAS", 390, "km", .58, t1=1.4); lab(s, 148.5, "UN IMPACT ÉNORME POUR UNE SI PETITE LUNE", .75, .22, 34, "yellow", 4)
lab(s, 151.4, "COMME L'ÉTOILE DE LA MORT", .86, .22, 40, dur=4.6); pill(s, 158.6, "LE PLUS PETIT OBJET ARRONDI PAR SA GRAVITÉ", .15, size=34)
stp(s, 163.2, "ÉTRANGE PAR SA CICATRICE", .25, .93, 44, "yellow", -.04, 3.5); s.done()
# 8 Japet
s = sh(166.9, 199.8, date="N°4", tag="JAPET"); s.world(**SAT(1700, 950, 220))
stp(s, 167.0, "N°4 · JAPET", .3, .12, 70, "yellow", -.04, 3.2); ev(s, 169.0, "PIA12604.jpg", C, "JAPET · CASSINI", .65, .5, 700, 700, 28.0, .04)
ctr(s, 169.2, "LARGEUR", 1470, "km", .3, t1=1.4); lab(s, 173.2, "UN CÔTÉ SOMBRE · UN CÔTÉ CLAIR", .45, .22, 40, dur=3.2)
lab(s, 177.0, "LA LUNE VOISINE PHOEBÉ JOUE UN RÔLE CLÉ", .58, .22, 34, "yellow", 4.4); lab(s, 181.5, "MATIÈRE SOMBRE → LA GLACE SE RÉCHAUFFE ET SE DÉPLACE", .7, .22, 32, dur=6.4)
stp(s, 188.2, "COMME UN COOKIE", .3, .85, 50, None, .05, 3); lab(s, 191.4, "UNE CRÊTE SUIT PRESQUE L'ÉQUATEUR", .93, .22, 36, dur=4.4)
stp(s, 196.4, "ÉTRANGE PAR SON MAQUILLAGE", .25, .8, 44, "yellow", -.04, 3.2); s.done()
# 9 Hyperion
s = sh(199.8, 230.5, date="N°3", tag="HYPÉRION"); s.world(**SAT(1700, 950, 220))
stp(s, 199.9, "N°3 · HYPÉRION", .3, .12, 70, "yellow", -.04, 3.4); ev(s, 203.9, "PIA14580.jpg", C, "HYPÉRION · CASSINI", .65, .5, 780, 780, 26.0, .05)
lab(s, 203.9, "UNE ÉPONGE", .3, .22, 56, "yellow", 2.2); pill(s, 205.9, "CRATÈRES PROFONDS", .42, size=36); pill(s, 207.5, "POREUSE · PLEINE DE VIDE", .5, size=36)
lab(s, 210.3, "PLUS GRANDE QUE MIMAS… MAIS PAS RONDE", .62, .22, 34, dur=5); lab(s, 215.3, "FORME IRRÉGULIÈRE", .72, .22, 36, dur=1.6)
lab(s, 218.7, "SURFACE CONFIRMÉE CHARGÉE ÉLECTRIQUEMENT", .82, .22, 34, "red", 5.5); stp(s, 224.3, "UNE ÉPONGE ÉLECTRISÉE", .2, .93, 44, "yellow", -.04, 2.6); stp(s, 227.0, "ÉTRANGE PAR SA MATIÈRE", .6, .93, 44, "yellow", .04, 3.3); s.done()
# 10 Encelade
s = sh(230.5, 261.5, date="N°2", tag="ENCELADE"); s.world(**SAT(1700, 950, 220))
lab(s, 230.7, "MAINTENANT LES DEUX MONDES QUI CHANGENT TOUT", .08, .4, 40, "yellow", 3); stp(s, 234.3, "N°2 · ENCELADE", .3, .18, 70, "yellow", -.04, 3.8)
ev(s, 238.2, "PIA14599.jpg", C, "ENCELADE · PANACHE · CASSINI", .65, .5, 780, 780, 23.0, .05)
lab(s, 238.2, "ELLE CRACHE DE L'EAU", .3, .22, 48, dur=2.8); pill(s, 241.3, "PANACHES REPÉRÉS EN 2005", .42, size=38); lab(s, 245.6, "ILS CONTIENNENT DE LA GLACE D'EAU", .55, .22, 34, dur=2.2)
lab(s, 250.2, "FISSURES DANS LA CROÛTE · OCÉAN CACHÉ", .65, .22, 36, "yellow", 4.8); stp(s, 256.0, "UN OCÉAN SOUS LA GLACE", .25, .85, 56, "yellow", -.04, 3.8); s.done()
s = sh(261.5, 293.3, date="2023", tag="ENCELADE"); s.world(**SAT(1700, 950, 220))
ev(s, 262.0, "PIA14599.jpg", C, "ENCELADE · CASSINI", .65, .5, 700, 700, 30.0, .04)
lab(s, 261.6, "DONNÉES DE CASSINI RÉEXAMINÉES", .1, .22, 38, dur=2.8); lab(s, 264.3, "PHOSPHATES DE SODIUM DANS LES GRAINS DE GLACE", .2, .22, 34, "yellow", 4.5)
lab(s, 267.8, "LE PHOSPHORE : UN INGRÉDIENT DE LA VIE SUR TERRE", .3, .22, 32, dur=3); ctr(s, 271.2, "PHOSPHATES VS OCÉANS TERRESTRES (LABO)", 100, "× plus", .45, t1=1.6)
stp(s, 277.8, "PAS UNE PREUVE DE VIE", .2, .7, 56, "red", -.05, 3); lab(s, 280.0, "SEULEMENT : LES INGRÉDIENTS SONT PEUT-ÊTRE RÉUNIS", .8, .22, 32, dur=3.4)
lab(s, 283.6, "OCÉAN RICHE EN COMPOSÉS ORGANIQUES", .88, .22, 34, dur=4.8); stp(s, 289.8, "ÉTRANGE PAR CE QU'ELLE CACHE", .22, .55, 44, "yellow", -.04, 3.2); s.done()
# 11 Titan
s = sh(293.3, 332.6, date="N°1", tag="TITAN"); s.world(**SAT(1700, 950, 220))
stp(s, 293.4, "N°1 · TITAN", .3, .12, 80, "yellow", -.04, 3.8); lab(s, 295.6, "LA PLUS GRANDE LUNE DE SATURNE", .22, .22, 38, dur=3)
ev(s, 301.4, "PIA11526.jpg", C, "TITAN · BRUME ORANGÉE · CASSINI", .65, .5, 760, 760, 14.0, .05)
pill(s, 301.4, "AZOTE ≈ 95 %", .7, size=38); pill(s, 303.6, "MÉTHANE ≈ 5 %", .78, size=38); lab(s, 308.3, "UNE BRUME ORANGÉE", .9, .22, 40, dur=1.8)
ctr(s, 316.6, "PRESSION AU SOL (× TERRE)", 1.5, "×", .22, dec=1, t1=1.2); ctr(s, 319.8, "TEMPÉRATURE", -179, "°C", .4, t1=1.4)
ev(s, 323.0, "PIA17159.jpg", C, "TITAN · CASSINI", .65, .5, 700, 617, 9.6, .05); lab(s, 323.0, "IL Y PLEUT", .6, .22, 56, "yellow", 1.4)
lab(s, 324.8, "NUAGES · RIVIÈRES · LACS · MERS", .72, .22, 36, dur=3.8); stp(s, 329.2, "PAS D'EAU", .25, .86, 70, "red", -.05, 1.8); lab(s, 330.2, "MÉTHANE ET ÉTHANE LIQUIDES", .93, .22, 36, dur=2.4); s.done()
s = sh(332.6, 373.2, date="TITAN", tag="TITAN"); s.world(**SAT(1700, 950, 220))
ev(s, 333.3, "PIA17655.jpg", C + " · carte radar", "TITAN · LACS DU PÔLE NORD · RADAR DE CASSINI", .65, .5, 760, 744, 18.4, .04)
lab(s, 333.3, "CERTAINS LACS : AUSSI GRANDS QUE LES GRANDS LACS AMÉRICAINS", .15, .22, 32, dur=3.4)
lab(s, 336.7, "UN CYCLE COMME CELUI DE L'EAU · MAIS AVEC DES HYDROCARBURES", .27, .22, 32, "yellow", 5.2)
lab(s, 342.7, "ÉVAPORATION → PLUIE → RIVIÈRES → LACS", .4, .3, 32, dur=8.4)
lab(s, 351.8, "SEULE LUNE À L'ATMOSPHÈRE VRAIMENT ÉPAISSE", .52, .22, 34, "yellow", 6)
s.add(358.5, type="options", title="PRESSION AU SOL", sc=1.3, x=.04, y=.62, items=[{"text": "MARS · MOINS DE 1/100 DE LA TERRE", "at": 0.0}, {"text": "VÉNUS · ≈ 90 FOIS LA TERRE", "at": 3.9}, {"text": "TITAN · ≈ 1,5 FOIS LA TERRE", "at": 7.3}], dur=14.7)
lab(s, 368.4, "LA PLUS PROCHE DE LA NÔTRE", .5, .22, 36, dur=4.2); s.done()
# 12 Huygens + ocean
s = sh(373.2, 400.2, date="HUYGENS", tag="TITAN"); s.world(**SAT(1700, 950, 220))
lab(s, 373.3, "LE SEUL PROBLÈME : LE RESTE", .08, .4, 46, "yellow", 2.2); pill(s, 375.8, "HUYGENS (ESA) · 14 JANVIER 2005", .2, size=38)
ev(s, 377.0, "PIA06173.jpg", C + " · ESA", "HUYGENS · DESCENTE SUR TITAN · 14 JANV. 2005", .66, .5, 840, 671, 19.0, .04)
ctr(s, 382.1, "DESCENTE SOUS PARACHUTE", 2.5, "h", .38, dec=1, t1=1.2); stp(s, 384.9, "1ER ATTERRISSAGE SYSTÈME SOLAIRE EXTÉRIEUR", .22, .58, 34, "green", -.04, 2.8)
lab(s, 388.3, "SOL : NEIGE TASSÉE OU SABLE MOUILLÉ", .72, .22, 34, dur=5.2); lab(s, 394.0, "≈ −180 °C", .85, .22, 50, dur=2.8)
lab(s, 397.2, "MAIS LE PLUS FOU : CE QU'IL Y A DESSOUS", .93, .3, 40, "yellow", 2.9); s.done()
s = sh(400.2, 427.7, date="SOUS LA GLACE", tag="TITAN"); s.world(**SAT(1700, 950, 220))
lab(s, 400.3, "LA ROTATION DE TITAN CHANGE DANS LE TEMPS (CASSINI)", .1, .4, 38, dur=5.5); lab(s, 405.0, "INDICE D'UN OCÉAN SOUS LA CROÛTE", .2, .4, 40, "yellow", 2.2)
lab(s, 407.2, "SA DÉFORMATION SOUS L'ATTRACTION DE SATURNE VA DANS LE MÊME SENS", .32, .4, 30, dur=3.6)
lab(s, 411.1, "UN LIQUIDE · PEUT-ÊTRE EAU + AMMONIAC", .45, .4, 40, dur=2.8); pill(s, 414.6, "PROFONDEUR : INCONNUE", .58, "r", size=40)
pill(s, 416.7, "QUELQUES DIZAINES DE KM, PEUT-ÊTRE PLUS", .66, size=34); stp(s, 419.1, "UNE COUCHE LIQUIDE : OUI", .35, .8, 50, "green", -.04, 2.4)
stp(s, 421.4, "ÉTRANGE : IL RESSEMBLE À LA TERRE ET N'A RIEN D'UNE TERRE", .4, .92, 34, "yellow", -.03, 5.2); s.done()
# 13 jeu de survie
s = sh(427.7, 463.1); s.world(**SAT(1650, 700, 240)); s.world(type="astronaut", x=500, y=800, s=70, vx=10, rot=.3)
lab(s, 427.8, "LE JEU DE LA SURVIE", .06, .4, 56, "yellow", 3); lab(s, 432.2, "TU AS UNE COMBINAISON PARFAITE", .14, .4, 40, dur=2.4)
lab(s, 434.6, "LA QUESTION : LEQUEL VAUT LE VOYAGE ?", .22, .4, 44, "yellow", 5.4)
s.add(440.0, type="options", title="LEQUEL VAUT LE VOYAGE ?", sc=1.4, x=.04, y=.34, items=[{"text": "MIMAS · UN CRATÈRE GÉANT", "at": 0.3}, {"text": "JAPET · UN PAYSAGE NOIR, UN BLANC", "at": 3.7}, {"text": "HYPÉRION · UNE ÉPONGE ÉLECTRISÉE", "at": 7.2}, {"text": "ENCELADE · DES GEYSERS", "at": 10.8}, {"text": "TITAN · PLUIE DE MÉTHANE, LACS D'HYDROCARBURES", "at": 12.7}], dur=23)
stp(s, 455.9, "MON CHOIX : TITAN", .7, .3, 60, "green", -.05, 4); lab(s, 458.0, "LE SEUL MONDE DE LA LISTE OÙ ON A POSÉ UNE SONDE", .93, .4, 34, dur=4.8); s.done()
# 14 inconnues + Dragonfly
s = sh(463.1, 501.4); s.world(**SAT(1650, 700, 240))
lab(s, 463.2, "CE QU'ON IGNORE ENCORE", .08, .4, 54, "yellow", 3)
s.add(463.5, type="options", title="3 INCONNUES", sc=1.4, x=.04, y=.2, items=[{"text": "PROFONDEUR DE L'OCÉAN DE TITAN : 10 KM ? 100 ?", "at": 0.1}, {"text": "VIE SUR ENCELADE : RIEN NE LE PROUVE, RIEN NE L'EXCLUT", "at": 4.0}, {"text": "NOMBRE DE LUNES : 250, 274, 293…", "at": 12.0}], dur=15.4)
lab(s, 478.7, "SAVOIR QU'ON NE SAIT PAS : C'EST LÀ QUE ÇA DEVIENT INTÉRESSANT", .72, .4, 34, "yellow", 5)
s.add(484.8, type="big", text="DRAGONFLY", size=100, x=.4, y=.3, tone="yellow", dur=4.9); lab(s, 485.2, "DRONE À ROTORS · TITAN · ARRIVÉE EN 2034", .48, .4, 40, dur=4.6)
lab(s, 490.3, "PLUSIEURS ENDROITS · PRÈS DE L'ÉQUATEUR", .6, .4, 36, dur=5.4); pill(s, 496.4, "LANCEMENT : 2028 AU PLUS TÔT", .75, size=40); pill(s, 499.1, "≈ 6 ANS DE VOYAGE", .85, "r", size=40); s.done()
# 15 recap
s = sh(501.4, 539.6); s.world(**SAT(1650, 700, 240))
lab(s, 501.5, "LES 5 MONDES", .06, .4, 56, "yellow", 2.2)
rows = [(503.4, "5 · MIMAS · CRATÈRE GÉANT (⅓ DU DIAMÈTRE)", None), (506.8, "4 · JAPET · DEUX TONS (MATIÈRE DE PHOEBÉ)", "r"), (510.3, "3 · HYPÉRION · ÉPONGE POREUSE ÉLECTRISÉE", None), (513.4, "2 · ENCELADE · GEYSERS · OCÉAN CACHÉ", "r"), (516.9, "1 · TITAN · PLUIE DE MÉTHANE · OCÉAN CACHÉ ?", None)]
for i, (t, txt, tone) in enumerate(rows): pill(s, t, txt, .2 + i * .1, tone, size=40)
stp(s, 522.3, "LES DEUX DU HAUT : UN OCÉAN CACHÉ", .35, .78, 50, "yellow", -.04, 5)
lab(s, 527.4, "EUROPE (JUPITER) AUSSI : UN OCÉAN SOUS LA GLACE (NASA)", .9, .4, 34, dur=4); lab(s, 531.4, "EUROPA CLIPPER : ≈ 50 SURVOLS", .95, .4, 34, dur=3.2)
s.add(534.9, type="big", text="POUR COMPRENDRE UN MONDE, REGARDE SOUS SA SURFACE", size=48, x=.5, y=.86, tone="yellow", dur=4.7); s.done()
# 16 regle revue
s = sh(539.6, 567.2); s.world(**SAT(1650, 600, 240))
lab(s, 539.7, "LA RÈGLE DU DÉBUT", .06, .4, 56, "yellow", 2)
s.add(541.7, type="options", title="CE QU'ON VOIT ≠ CE QU'IL Y A DESSOUS", sc=1.3, x=.04, y=.2, items=[{"text": "MIMAS · UNE LUNE QUI A ENCAISSÉ UN CHOC", "at": 545.9 - 541.7}, {"text": "JAPET · DE LA POUSSIÈRE DÉPOSÉE", "at": 549.6 - 541.7}, {"text": "HYPÉRION · UN TAS DE ROCHES POREUX", "at": 553.4 - 541.7}, {"text": "ENCELADE ET TITAN · UN OCÉAN CACHÉ", "at": 557.0 - 541.7}], dur=25.5)
s.add(563.2, type="big", text="UN OCÉAN POURRAIT-IL ABRITER AUTRE CHOSE QUE DE L'EAU ?", size=44, x=.5, y=.9, tone="yellow", dur=4); s.done()
# 17 verite
s = sh(567.2, 579.8); s.world(**SAT(1450, 560, 300)); s.world(type="astronaut", x=800, y=800, s=70, vx=-10, rot=.3)
s.add(568.7, type="big", text="SATURNE, C'EST PLUS QUE DES ANNEAUX", size=64, x=.5, y=.2, dur=3.4); lab(s, 571.4, "UN LABORATOIRE DE MONDES ÉTRANGES", .35, .4, 48, "yellow", 3)
lab(s, 573.9, "CASSINI · HUYGENS · BIENTÔT DRAGONFLY", .5, .4, 44, dur=5.6); s.done()
# 18 fin
last = 590.45 + 0.8
s = sh(579.8, 586.4, cam={"zoomFrom": 1.1, "zoomTo": 1.0}); s.world(**SAT(1450, 560, 300))
lab(s, 580.0, "lequel mettrais-tu en numéro 1 ?", .1, .4, 56, "yellow", 4); lab(s, 585.0, "dis-le en commentaire", .9, .4, 62, dur=1.3); s.done()
s = sh(586.4, 590.45, cam={"zoomFrom": 1.0, "zoomTo": 1.04}, trans="fade"); s.world(**SAT(960, 960, 100))
s.add(586.4, type="endcard", text="MERCI D'AVOIR REGARDÉ", ask="LEQUEL EST TON N°1 ?"); s.done(last)
json.dump({"width": W, "height": H, "fps": 30, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)):
    assert abs(S[i]["start"] - S[i-1]["end"]) < .02, (i, S[i-1]["end"], S[i]["start"])
