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
MARS = lambda x, y, r, **k: PL("mars", x, y, r, seed=k.get("seed", 5), light=k.get("light", -1.6), spin=k.get("spin", .01))
SUN = lambda x, y, r: {"type": "sun", "x": x, "y": y, "r": r, "surface": True}
EARTH = lambda x, y, r: PL("earth", x, y, r, seed=2, light=2.6, spin=.03)
CR = "NASA/JPL"
BG = lambda: MARS(1700, 1000, 300)
# 1 hook 0-20.6
s = sh(0, 20.6, cam={"zoomFrom": 1, "zoomTo": 1.1, "fx": .65}); s.world(**MARS(1450, 600, 300, light=2.6)); s.world(type="astronaut", x=700, y=700, s=70, vx=12, rot=.3)
s.add(.3, type="title", text="MARS", sub="LES 7 DANGERS, CLASSÉS", dur=4.4)
stp(s, 8.0, "PAS DU TOUT", .3, .75, 70, "red", -.05, 3.0)
ctr(s, 12.0, "CHOSES QUI PEUVENT T'Y TUER", 7, "", .45, t1=1.6)
s.add(15.0, type="big", text="LE PLUS ACCUEILLANT… ET 7 DANGERS", size=58, x=.4, y=.3, tone="yellow", dur=5.2); s.done()
# 2 promesse 20.6-34.8
s = sh(20.6, 34.8); s.world(**MARS(1550, 600, 280))
lab(s, 20.8, "UN CLASSEMENT", .1, .4, 50, "yellow", 4)
s.add(23.0, type="options", title="DU MOINS MORTEL AU PLUS MORTEL", sc=1.4, x=.04, y=.25, items=[{"text": "7 DANGERS CLASSÉS", "at": 0.6}, {"text": "LES VRAIS CHIFFRES NASA ET ESA", "at": 4.0}, {"text": "À LA FIN : LEQUEL GAGNE ?", "at": 8.6}], dur=11.5); s.done()
# 3 regle 34.8-43.2
s = sh(34.8, 43.2); s.world(**MARS(1550, 600, 280))
lab(s, 35.0, "UNE RÈGLE À RETENIR", .12, .4, 58, "yellow", 6)
s.add(37.6, type="big", text="UN DANGER LENT", size=76, x=.4, y=.4, dur=5.0); s.add(39.4, type="big", text="PEUT ÊTRE PLUS GRAVE QU'UN DANGER RAPIDE", size=52, x=.4, y=.58, tone="yellow", dur=3.6); s.done()
# 4 decor 43.2-75.6
s = sh(43.2, 63.1, date="MARS", tag="LE DÉCOR"); s.world(**MARS(1650, 950, 320))
lab(s, 43.4, "COMMENÇONS PAR LE DÉCOR", .1, .4, 44, "yellow", 1.6)
pill(s, 44.9, "4E PLANÈTE À PARTIR DU SOLEIL", .22, size=38); ctr(s, 47.5, "JOUR MARTIEN (ENV.)", 24.65, "h", .34, dec=2, t1=1.6); ctr(s, 51.7, "GRAVITÉ (ENV.)", 38, "% de la Terre", .5, t1=1.4)
stp(s, 54.2, "OLYMPUS MONS", .3, .74, 56, "yellow", -.04, 4.0); ctr(s, 57.0, "HAUTEUR (ESA, ENV.)", 25, "–26 km", .84, t1=1.4); s.done()
s = sh(63.1, 75.6, date="VALLES", tag="LE DÉCOR"); s.world(**MARS(1650, 950, 320))
ev(s, 63.2, "PIA06926.jpg", CR, "VALLES MARINERIS · MOSAÏQUE", .66, .4, 900, 450, 12.3, .04)
ctr(s, 65.5, "LONGUEUR (ENV.)", 4000, "km", .5, t1=1.6, x=.04); lab(s, 70.3, "SPECTACULAIRE", .74, .4, 52, "yellow", 2.4); lab(s, 72.9, "MAIS PAS ACCUEILLANT", .86, .4, 52, dur=2.6); s.done()
# 5 comment je classe 75.6-91.1
s = sh(75.6, 91.1, tag="LE CLASSEMENT"); s.world(**MARS(1650, 950, 320))
lab(s, 75.8, "COMMENT JE CLASSE ?", .1, .4, 50, "yellow", 1.8)
pill(s, 77.4, "CE QUI T'ACHÈVE LE PLUS VITE", .26, size=38); pill(s, 80.6, "ÉQUIPEMENT NORMAL D'ASTRONAUTE", .36, size=38); pill(s, 83.0, "PUIS CE QUI MENACE SUR LA DURÉE", .46, "r", size=38)
lab(s, 84.6, "PLUS LE NUMÉRO EST PETIT, MOINS TU AS DE CHANCES", .66, .4, 36, dur=2.6); s.add(89.5, type="big", text="QU'EST-CE QUI TE TUERAIT EN PREMIER ?", size=48, x=.4, y=.82, tone="yellow", dur=1.6); s.done()
# 6 voyage 91.1-130.5
s = sh(91.1, 130.5, date="LE VOYAGE", tag="Y ARRIVER"); s.world(**SUN(260, 560, 100)); s.world(**EARTH(800, 560, 55)); s.world(**MARS(1250, 560, 40))
lab(s, 91.3, "D'ABORD, IL FAUT Y ARRIVER", .1, .4, 44, "yellow", 4.0)
pill(s, 96.1, "VITESSES DIFFÉRENTES AUTOUR DU SOLEIL", .24, size=36); ctr(s, 99.6, "FENÊTRE DE LANCEMENT TOUS LES (ENV.)", 26, "mois", .36, t1=1.4); lab(s, 105.5, "FENÊTRE RATÉE : 2 ANS D'ATTENTE", .54, .4, 36, "yellow", 2.4)
ev(s, 108.1, "NHQ202007300016.jpg", "NASA/Joel Kowsky", "PERSEVERANCE · LANCEMENT · 30 JUIL. 2020", .78, .5, 380, 562, 16.0, .04)
stp(s, 108.2, "30 JUIL. 2020", .32, .68, 50, "yellow", -.04, 3.5); pill(s, 112.5, "ARRIVÉE : 18 FÉV. 2021", .76, size=36); ctr(s, 116.2, "VOYAGE", 203, "jours", .86, t1=1.4, x=.04)
lab(s, 119.4, "UN ÉQUIPAGE : 7 MOIS À L'ALLER", .1, .4, 36, dur=3.6); lab(s, 123.2, "+ L'ATTENTE SUR PLACE + 7 MOIS AU RETOUR", .18, .4, 34, "yellow", 4.4); lab(s, 127.8, "ON NE FAIT PAS DEMI-TOUR", .26, .4, 40, "yellow", 2.2); s.done()
VERD = lambda s, t, text, y=.9: s.add(t, type="big", text=text, size=44, x=.4, y=y, tone="yellow", dur=4.5)
# 7 solitude 130.5-159.6
s = sh(130.5, 159.6, date="N°7", tag="LA SOLITUDE"); s.world(**EARTH(300, 900, 90)); s.world(**MARS(1650, 950, 320))
stp(s, 130.6, "N°7 · LA SOLITUDE", .3, .18, 60, "yellow", -.04, 4.0); lab(s, 138.5, "LE MOINS MORTEL DE LA LISTE", .1, .5, 38, dur=3.5)
ctr(s, 139.0, "SIGNAL MARS → TERRE (ENV.)", 22, "minutes au plus", .3, t1=1.6); pill(s, 144.9, "3 MIN QUAND ELLES SONT PROCHES", .46, size=38); pill(s, 147.0, "22 MIN QUAND ELLES SONT ÉLOIGNÉES", .56, size=38)
lab(s, 148.1, "UNE ANALYSE NASA : ≈ 24 MIN AU MAXIMUM", .7, .4, 34, "yellow", 4.0); lab(s, 153.4, "LES SOURCES NE S'ACCORDENT PAS", .78, .4, 34, dur=3.0)
s.add(155.0, type="big", text="½ H À 1 H POUR UNE QUESTION", size=52, x=.4, y=.9, tone="yellow", dur=4.4); s.done()
# 7b imagine 159.6-174.5
s = sh(159.6, 174.5, tag="LA SOLITUDE"); s.world(**EARTH(300, 900, 90)); s.world(**MARS(1650, 950, 320))
lab(s, 159.7, "IMAGINE", .1, .4, 50, "yellow", 1.8); pill(s, 161.4, "PROBLÈME AVEC TON RÉSERVOIR D'OXYGÈNE", .24, "r", size=38); pill(s, 163.2, "TU APPELLES LA TERRE", .34, size=38)
ctr(s, 164.7, "TA VOIX ARRIVE EN (AU MIEUX)", 3, "minutes", .46, t1=1.2); ctr(s, 168.1, "LA RÉPONSE REVIENT EN", 3, "minutes", .6, t1=1.2)
stp(s, 170.2, "PAS DE CONVERSATION", .3, .8, 48, "red", -.04, 2.6); lab(s, 172.8, "TU DEVRAS TE DÉBROUILLER", .92, .4, 40, "yellow", 1.7); s.done()
# 7c verdict 174.5-179.1
s = sh(174.5, 179.1, tag="VERDICT N°7"); s.world(**MARS(1650, 950, 320))
s.add(174.6, type="big", text="VERDICT", size=90, x=.4, y=.3, tone="yellow", dur=1.4); lab(s, 175.2, "ELLE NE TUE PAS…", .48, .4, 44, dur=2.0); lab(s, 177.0, "MAIS ELLE AGGRAVE TOUS LES AUTRES", .62, .4, 44, "yellow", 2.0); s.done()
# 8 sol 179.1-222.3
s = sh(179.1, 197.1, date="N°6", tag="LE SOL"); s.world(**MARS(1700, 1000, 300))
stp(s, 179.2, "N°6 · LE SOL TOXIQUE", .3, .12, 56, "yellow", -.04, 4.0)
ev(s, 181.3, "KSC-07PD-1085.jpg", "NASA/KSC", "PHOENIX · PRÉPARATION AU SOL · 2007", .78, .5, 380, 572, 16.0, .04)
pill(s, 181.4, "SONDE PHOENIX · NASA · 2008", .3, size=38); pill(s, 183.3, "A TROUVÉ DES PERCHLORATES", .4, "r", size=38)
ctr(s, 186.8, "DANS LES 3 ÉCHANTILLONS", .3, "% (QUELQUES DIXIÈMES)", .54, dec=1, t1=1.4); lab(s, 191.4, "PEUVENT PERTURBER LA THYROÏDE", .74, .4, 36, "yellow", 3.6); lab(s, 195.0, "(CHEZ L'ÊTRE HUMAIN)", .82, .4, 32, dur=2.0); s.done()
s = sh(197.1, 222.3, tag="LE SOL"); s.world(**MARS(1700, 1000, 300))
lab(s, 197.2, "PETER SMITH · RESPONSABLE SCIENTIFIQUE DE PHOENIX", .1, .4, 32, dur=4.4)
pill(s, 199.0, "« Y RÉFLÉCHIR AVANT D'Y VIVRE »", .22, size=38); lab(s, 202.7, "SAMUEL KOUNAVES : PLUS NUANCÉ", .38, .4, 38, "yellow", 3.0); lab(s, 205.9, "MÊME LE SEL DE TABLE EST TOXIQUE À HAUTE DOSE", .48, .4, 32, dur=2.6)
stp(s, 208.5, "PAS UN POISON IMMÉDIAT", .3, .62, 48, "green", -.04, 4.6); lab(s, 214.2, "ILS POURRAIENT AUSSI DEVENIR UNE SOURCE D'OXYGÈNE", .78, .4, 30, "yellow", 3.0)
VERD(s, 217.4, "VERDICT : DANGER DE LONG TERME", .9); s.done()
# 9 gravite 222.3-252.0
s = sh(222.3, 252.0, date="N°5", tag="LA GRAVITÉ"); s.world(**MARS(1700, 1000, 300))
stp(s, 222.4, "N°5 · LA GRAVITÉ", .3, .12, 60, "yellow", -.04, 4.0); ctr(s, 224.3, "TON POIDS SUR MARS (ENV.)", 38, "%", .3, t1=1.4); pill(s, 227.6, "TU SAUTES PLUS HAUT", .46, size=38); pill(s, 229.6, "TU PORTES PLUS LOURD", .56, size=38)
lab(s, 232.9, "MAIS TON CORPS EST FAIT POUR LA GRAVITÉ TERRESTRE", .7, .4, 34, "yellow", 3.6); lab(s, 237.1, "L'APESANTEUR AFFAIBLIT MUSCLES ET OS", .8, .4, 34, dur=3.0)
s.add(239.2, type="big", text="À 38 % PENDANT DES ANNÉES ?", size=44, x=.4, y=.84, tone="yellow", dur=4.0); VERD(s, 249.1, "VERDICT : UNE INCONNUE", .92); s.done()
# 10 tempetes 252.0-291.9
s = sh(252.0, 291.9, date="N°4", tag="LES TEMPÊTES"); s.world(**MARS(1700, 1000, 300))
stp(s, 252.1, "N°4 · LES TEMPÊTES DE POUSSIÈRE", .3, .12, 50, "yellow", -.04, 4.2); lab(s, 254.7, "ELLES COUVRENT PARFOIS UNE GRANDE PARTIE DE LA PLANÈTE (NASA)", .24, .4, 30, dur=4.8); lab(s, 260.1, "DES MOIS POUR QUE LA POUSSIÈRE RETOMBE", .32, .4, 32, "yellow", 3.6)
ev(s, 264.0, "PIA22329.jpg", CR, "TEMPÊTE DE POUSSIÈRE · 6 JUIN 2018 · MARCI", .66, .56, 1000, 500, 16.5, .04)
pill(s, 264.2, "JUIN 2018 · ROVER OPPORTUNITY", .46, "r", size=36); pill(s, 271.1, "DERNIER SIGNAL : 10 JUIN", .56, size=38); ctr(s, 273.8, "COMMANDES SANS RÉPONSE", 1000, "+", .68, t1=1.4)
stp(s, 279.4, "FIN : 13 FÉV. 2019", .25, .82, 48, "red", -.04, 3.0); lab(s, 280.2, "CONÇU POUR ≈ 90 JOURS MARTIENS", .92, .4, 34, dur=3.0); s.add(283.3, type="big", text="IL A VÉCU 14 ANS ET DEMI", size=48, x=.4, y=.92, tone="yellow", dur=2.4)
VERD(s, 285.7, "PAS TON CASQUE… TON ÉNERGIE", .1); s.done()
# 11 radiations 291.9-325.1
s = sh(291.9, 325.1, date="N°3", tag="LES RADIATIONS"); s.world(**MARS(1700, 1000, 300))
stp(s, 292.0, "N°3 · LES RADIATIONS", .3, .12, 56, "yellow", -.04, 4.2); lab(s, 299.0, "SUR TERRE : ATMOSPHÈRE ET CHAMP MAGNÉTIQUE", .24, .4, 32, dur=4.0); lab(s, 302.7, "SUR MARS : ATMOSPHÈRE TRÈS MINCE", .32, .4, 34, "yellow", 3.0)
ev(s, 300.0, "PIA17600.jpg", CR, "RADIATION MESURÉE SUR MARS · CURIOSITY · RAD", .68, .5, 720, 540, 4.6, .03)
ev(s, 304.8, "PIA17601.jpg", CR, "RADIATIONS · TRAJET ET SÉJOUR · CURIOSITY RAD", .72, .5, 520, 588, 18.5, .03)
ctr(s, 300.0, "EN SURFACE (CURIOSITY)", .64, "mSv/jour", .46, dec=2, t1=1.6); pill(s, 304.8, "180 J ALLER · 500 J SUR PLACE · 180 J RETOUR", .6, size=30)
ctr(s, 309.0, "TOTAL ESTIMÉ PAR LA NASA (ENV.)", 1, "sievert", .72, t1=1.4); lab(s, 313.8, "PAS UN DANGER EN UNE MINUTE", .86, .4, 36, dur=3.0); lab(s, 317.0, "ÇA S'ACCUMULE, SANS QUE TU LE SENTES", .92, .4, 34, "yellow", 3.2); VERD(s, 320.5, "VERDICT : TUEUR SILENCIEUX", .1); s.done()
# 12 froid 325.1-350.7
s = sh(325.1, 350.7, date="N°2", tag="LE FROID"); s.world(**MARS(1700, 1000, 300))
stp(s, 325.2, "N°2 · LE FROID", .3, .12, 60, "yellow", -.04, 4.0); ctr(s, 327.5, "TEMPÉRATURE MOYENNE (ENV.)", -60, "°C", .3, t1=1.8)
lab(s, 330.7, "SELON LES SOURCES : DE -53 À -65 °C", .46, .4, 36, "yellow", 3.6); lab(s, 334.8, "RETIENS : ≈ -60 °C", .54, .4, 44, dur=2.2); lab(s, 337.1, "C'EST UNE MOYENNE : DES ENDROITS PLUS FROIDS, D'AUTRES PLUS DOUX", .64, .4, 30, dur=4.0)
lab(s, 341.2, "SANS COMBINAISON CHAUFFÉE, AUCUN T-SHIRT NE TE SAUVE", .76, .4, 32, "yellow", 3.4); VERD(s, 344.7, "VERDICT : MORTEL, MAIS ON S'EN PROTÈGE", .9); s.done()
# 13 air 350.7-397.0
s = sh(350.7, 371.8, date="N°1", tag="L'AIR"); s.world(**MARS(1700, 1000, 300))
stp(s, 350.8, "N°1 · L'AIR", .3, .12, 70, "red", -.04, 4.0); lab(s, 357.0, "CELUI QUI TE TUERAIT EN PREMIER", .24, .4, 40, "yellow", 2.0); ctr(s, 354.4, "GAZ CARBONIQUE (ENV.)", 95, "%", .3, t1=1.4)
pill(s, 358.2, "PRESSION < 1/100 DE LA TERRE", .5, size=38); ctr(s, 360.7, "PRESSION MOYENNE (NASA, ENV.)", 6, "millibars", .62, t1=1.2); stp(s, 363.7, "TU NE RESPIRES PAS", .3, .82, 56, "red", -.04, 4.0); lab(s, 368.4, "SANS COMBINAISON PRESSURISÉE : QUELQUES INSTANTS", .92, .4, 30, dur=3.2); s.done()
s = sh(371.8, 397.0, tag="L'AIR · MOXIE"); s.world(**MARS(1700, 1000, 300))
lab(s, 371.9, "LA BONNE NOUVELLE", .1, .4, 46, "green", 2.8); lab(s, 374.2, "ON FABRIQUE DE L'OXYGÈNE SUR PLACE", .2, .4, 36, dur=3.6)
ev(s, 374.8, "PIA24203.jpg", CR, "MOXIE · INSTRUMENT DE PERSEVERANCE", .7, .5, 720, 540, 17.5, .04)
pill(s, 375.5, "MOXIE · PERSEVERANCE", .34, size=38); pill(s, 377.6, "CO2 → OXYGÈNE", .44, size=38); ctr(s, 380.6, "AU TOTAL (NASA)", 122, "grammes", .58, t1=1.4); lab(s, 383.3, "≈ UN PETIT CHIEN PENDANT 10 H", .74, .4, 34, "yellow", 2.4)
lab(s, 385.8, "C'EST PEU… MAIS UNE PREMIÈRE", .84, .4, 36, dur=4.0); VERD(s, 390.2, "VERDICT : L'AIR TE TUE EN PREMIER", .92); s.done()
# 14 nuance 397.0-418.6
s = sh(397.0, 418.6, tag="UNE NUANCE"); s.world(**MARS(1700, 1000, 300))
lab(s, 397.1, "UNE NUANCE IMPORTANTE", .1, .4, 46, "yellow", 3.0); s.add(401.0, type="big", text="DE LA GLACE D'EAU", size=64, x=.4, y=.3, tone="green", dur=3.4); pill(s, 401.2, "PHOENIX · 2008 · PRÈS DU PÔLE NORD", .46, size=38)
pill(s, 406.4, "DE QUOI BOIRE", .58, size=38); pill(s, 408.8, "OXYGÈNE + CARBURANT (AVEC DE L'ÉLECTRICITÉ)", .68, size=34); lab(s, 413.5, "SURVIVRE… OU PEUT-ÊTRE RESTER", .84, .4, 40, "yellow", 4.0); s.done()
# 15 test 418.6-451.9
s = sh(418.6, 451.9, tag="TES OPTIONS"); s.world(**MARS(1700, 1000, 300))
s.add(418.8, type="options", title="TU TE POSES SUR MARS, COMBINAISON DE BASE", sc=1.3, x=.04, y=.14, items=[{"text": "RESPIRER L'AIR : 95 % DE CO2", "at": 425.0 - 418.8, "out": 428.0 - 418.8}, {"text": "SORTIR SANS PROTECTION : ≈ -60 °C", "at": 428.8 - 418.8, "out": 431.8 - 418.8}, {"text": "RESTER DES MOIS : LES RADIATIONS S'ACCUMULENT", "at": 432.8 - 418.8}, {"text": "TOUCHER LA POUSSIÈRE : LES PERCHLORATES", "at": 437.1 - 418.8}, {"text": "ATTENDRE UN CONSEIL DE LA TERRE : 3 À 22 MIN", "at": 440.7 - 418.8}], dur=32.0)
lab(s, 444.7, "CHAQUE MISSION : UN SYSTÈME FERMÉ", .82, .4, 44, "yellow", 3.0); lab(s, 447.8, "PROTÉGER · CHAUFFER · FILTRER · RECYCLER", .92, .4, 36, dur=4.0); s.done()
# 16 a verifier 451.9-477.5
s = sh(451.9, 477.5, tag="À VÉRIFIER"); s.world(**MARS(1700, 1000, 300))
stp(s, 452.0, "À VÉRIFIER", .3, .14, 90, "yellow", -.05, 3.2); lab(s, 453.6, "LES CHIFFRES VARIENT SELON LES SOURCES", .3, .4, 38, dur=2.4); pill(s, 456.0, "TEMPÉRATURE MOYENNE", .42, size=36); pill(s, 457.4, "HAUTEUR D'OLYMPUS MONS", .5, size=36); pill(s, 458.8, "LONGUEUR DE VALLES MARINERIS", .58, size=36); pill(s, 460.2, "DÉLAI RADIO MAXIMAL", .66, size=36)
lab(s, 461.6, "ORDRES DE GRANDEUR : « ENVIRON »", .78, .4, 36, "yellow", 3.0); lab(s, 464.7, "LE CLASSEMENT : UN JUGEMENT (ÉQUIPEMENT NORMAL)", .86, .4, 32, dur=7.0); lab(s, 471.9, "GRAVITÉ MARTIENNE : UNE VRAIE INCONNUE", .94, .4, 34, "yellow", 5.4); s.done()
# 17 resume 477.5-496.5
s = sh(477.5, 496.5, tag="RÉSUMÉ"); s.world(**MARS(1700, 1000, 300))
lab(s, 477.6, "LE CLASSEMENT", .08, .4, 52, "yellow", 1.6)
rows = [(479.2, "7 · LA SOLITUDE", None), (480.8, "6 · LE SOL TOXIQUE", "r"), (482.7, "5 · LA GRAVITÉ", None), (484.6, "4 · LES TEMPÊTES DE POUSSIÈRE", "r"), (486.6, "3 · LES RADIATIONS", None), (488.3, "2 · LE FROID", "r"), (490.0, "1 · L'AIR", None)]
for i, (t, txt, tone) in enumerate(rows): pill(s, t, txt, .2 + i * .085, tone, size=38)
lab(s, 491.8, "LES 2 DERNIERS : VITE", .84, .4, 36, "yellow", 2.0); lab(s, 493.9, "LES 5 AUTRES : SUR LA DURÉE", .92, .4, 36, dur=2.6); s.done()
# 18 regle revue 496.5-518.9
s = sh(496.5, 518.9, tag="LA RÈGLE"); s.world(**MARS(1700, 1000, 300))
lab(s, 496.6, "LA RÈGLE DU DÉBUT", .08, .4, 52, "yellow", 1.8); s.add(498.3, type="big", text="UN DANGER LENT PEUT ÊTRE PLUS GRAVE", size=50, x=.4, y=.22, dur=4.0)
pill(s, 502.6, "L'AIR : ON LE CONTOURNE (COMBINAISON, BASE FERMÉE)", .38, size=34); pill(s, 507.7, "LES RADIATIONS QUI S'ACCUMULENT", .5, "r", size=36); pill(s, 510.0, "LE SOL QU'ON RESPIRE", .6, "r", size=36); pill(s, 512.2, "LA GRAVITÉ QU'ON NE COMPREND PAS", .7, "r", size=36)
lab(s, 514.5, "ILS NE SE VOIENT PAS : ON LES SURVEILLE DE PRÈS", .86, .4, 34, "yellow", 4.0); s.done()
# 19 verite 518.9-540.0
s = sh(518.9, 540.0); s.world(**MARS(1450, 560, 300, light=2.6)); s.world(type="astronaut", x=800, y=800, s=70, vx=-10, rot=.3)
s.add(519.1, type="big", text="MARS N'EST PAS UNE TERRE ROUGE", size=60, x=.4, y=.18, dur=4.0); lab(s, 522.3, "PRESQUE TOUT EST À L'ENVERS DE CE QU'IL TE FAUT", .34, .4, 38, dur=3.2); lab(s, 525.5, "TROP FROID · TROP MINCE · TROP IRRADIÉ", .46, .4, 40, "yellow", 3.0)
lab(s, 528.6, "MAIS LE SEUL MONDE À PORTÉE OÙ ON PEUT ESPÉRER RESTER", .6, .4, 34, dur=4.4); lab(s, 536.1, "LES BONNES MACHINES · LES BONNES RÈGLES · DE LA PATIENCE", .76, .4, 34, "yellow", 3.6); s.done()
# 20 fin
last = 550.0 + 0.8
s = sh(540.0, 545.8, cam={"zoomFrom": 1.1, "zoomTo": 1.0}); s.world(**MARS(1450, 560, 300, light=2.6))
lab(s, 540.2, "lequel de ces 7 dangers te fait le plus peur ?", .12, .4, 50, "yellow", 4.4); lab(s, 544.6, "dis-le en commentaire", .9, .4, 62, dur=1.2); s.done()
s = sh(545.8, 550.0, cam={"zoomFrom": 1.0, "zoomTo": 1.04}, trans="fade"); s.world(**MARS(960, 960, 100))
s.add(545.8, type="endcard", text="MERCI D'AVOIR REGARDÉ", ask="LEQUEL TE FAIT LE PLUS PEUR ?"); s.done(last)
json.dump({"width": W, "height": H, "fps": 30, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)):
    assert abs(S[i]["start"] - S[i-1]["end"]) < .02, (i, S[i-1]["end"], S[i]["start"])
