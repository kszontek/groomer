# ============================================================================
#  INTERAKTYWNE STRZYŻENIE GOLDEN DOODLE  —  Blender 4.2–5.x, Cycles
#
#  URUCHOMIENIE
#    * zakładka Scripting → otwórz ten plik → Run Script (Alt+P)
#    * bez okna:  blender -b --factory-startup -P strzyzenie_doodle.py -- klatki 60 150
#
#  JAK STRZYC
#    Widok 3D → klawisz N → zakładka "Groomer":
#      [Strzyż myszą]     prowadź kursor po psie i trzymaj lewy przycisk;
#                         Ctrl+kółko = długość nasadki, Esc = koniec
#      [Gotowe ruchy]     przykładowa animacja maszynki (tworzy się od razu)
#      [Zacznij od nowa]  sierść odrasta, kępki znikają
#    Potem spacja odtwarza całość. Animację zawsze odtwarzaj od klatki 1:
#    strzyżenie jest symulacją i pamięta poprzednie klatki.
#
#  CO POWSTAJE (w nowej scenie "Strzyzenie_Doodle"; Twoje sceny zostają nietknięte)
#    Pies_Baza         siatka psa + modyfikator "Maska strzyżenia" (Geometry Nodes):
#                      Geometry Proximity do Clipper_Brush → atrybuty
#                      maska_ciecia, dlugosc_ciecia oraz kolor Maska_Ciecia
#    Futro_Zrodlo      Hair Curves: Interpolate → Clump → Curl → Noise → Frizz
#                      → grubość; tu zmieniaj wygląd sierści (obiekt jest ukryty)
#    Futro             to samo futro po strzyżeniu (Trim Curve według maski)
#    Clipper_Brush     kula mierząca odległość; do niej przypięta jest maszynka
#    Emiter_Sierci     cząsteczki Emitter/Newtonian z kolekcji Shorn_Hair_Tuft
#    Stol, Podloga     kolizje, na których osiada sierść
#
#  Cząsteczki Blendera nie potrafią same czytać maski, która zmienia się w czasie.
#  Dlatego skrypt co kilka klatek liczy, ile sierści właśnie ścięto (maska rośnie),
#  i dodaje na ten odcinek emiter z odpowiednią liczbą kępek. Gdzie nic nie
#  ścięto, tam nic nie spada.
# ============================================================================
import bpy, json, math, os, sys
import numpy as np
from mathutils import Matrix, Quaternion, Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

# ---------------------------------------------------------------- ŚCIEŻKI ---
FOLDER = "D:/gra/strzyzenie_doodle/"
BAZA = FOLDER + "baza/pies_wzor"                # .json + .bin z siatką psa (starszy: baza/pies_charlie)
OBIEKT_PSA = ""              # nazwa Twojej siatki psa w otwartym pliku; "" = pies z BAZA
PLIK_BLEND = FOLDER + "strzyzenie_doodle.blend"
FOLDER_RENDER = FOLDER + "rendery/"

# ------------------------------------------------------------- MASZYNKA [m] ---
PROMIEN_CIECIA = 0.05        # bliżej niż tyle od Clipper_Brush włos zostaje ścięty
WYSOKOSC_CIECIA = 0.010      # długość sierści po strzyżeniu (nasadka)
MIEKKI_BRZEG = 0.25          # jaka część promienia to łagodne przejście

# ------------------------------------------------------ SPADAJĄCA SIERŚĆ ---
KEPEK_NA_DM2 = 90            # ile kępek z 1 dm² ściętej sierści
ZYCIE = 200                  # [klatki]; potem kępka leży nieruchomo
ZOSTAJA_PO_ZYCIU = True      # False = kępki znikają po ZYCIE klatkach
ODPYCHANIE = 0.5             # [m/s] Normal Velocity, od maszynki
TLUMIENIE = 0.10             # Damping
GRAWITACJA_SCENY = 9.81      # [m/s²]
ODCINEK = 6                  # [klatki] jak często sprawdzać, ile ścięto

# ------------------------------------------------------- GRUBOŚĆ WŁOSA [m] ---
SREDNICA_NASADA = 0.0010
SREDNICA_KONCOWKA = 0.0002

# ---------------------------------------------------------------- GĘSTOŚĆ ---
DZIECI_RENDER = 110          # pasm potomnych na jeden włos-przewodnik w renderze
DZIECI_PODGLAD = 4           # to samo w oknie 3D (mniej = płynniejsze strzyżenie)
ODSTEP_PRZEWODNIKOW = 0.0110 # [m] odstęp przewodników na tułowiu = szerokość kosmyka
ODSTEP_DROBNY = 0.0068       # [m] odstęp na pysku i łapach

# --------------------------------------------------------------- DŁUGOŚĆ [m] ---
MIN_DLUGOSC = 0.003
MAX_DLUGOSC = 0.075
DLUGOSC = dict(
    tulow=0.052, klatka=0.058, szyja=0.052, nogi=0.040, lapy=0.016,
    uszy=0.070, czolo=0.044, pysk=0.030, broda=0.044, nos=0.004, oczy=0.006, ogon=0.070)
LOSOWA_DLUGOSC = 0.14

# ------------------------------------------------------- UKŁADANIE I LOKI ---
UNIESIENIE = 0.20            # 0 = futro przylega, 1 = sterczy
GRAWITACJA = 0.85            # jak mocno opadają końcówki
ROZRZUT_KIERUNKU = 8        # [stopnie]
FALA_DLUGOSC = 0.030         # [m] długość jednego skrętu kosmyka
FALA_SILA = 0.112            # wychylenie skrętu względem długości włosa
KEPKI_SILA = 0.60            # Clump
KEPKI_KSZTALT = 0.38
KEPKI_ROZWARCIE = 0.0024     # [m]
LOK_PROMIEN = 0.0011         # [m] Curl: drobny skręt włosów wewnątrz kosmyka
LOK_CZESTOTLIWOSC = 1.8
SZUM_SILA = 0.0016           # [m] Noise
SZUM_SKALA = 14.0
PUCH_SILA = 0.0006           # [m] Frizz

# ---------------------------------------- MATERIAŁ (Principled Hair, melanina) ---
MELANINA_JASNA = 0.128       # czoło, kufa, pierś
MELANINA_CIEMNA = 0.23       # uszy, łapy, ogon, okolice pyska
MELANINA_NASADA = 1.18       # nasada ciemniejsza od końcówki
MELANINA_RUDOSC = 0.62       # 0 = chłodny brąz, 1 = rudy
ODCIEN = (1.0, 0.66, 0.60)
SZORSTKOSC = 0.40
SZORSTKOSC_PROMIEN = 0.52
LOSOWY_KOLOR = 0.18
LOSOWA_SZORSTKOSC = 0.25

# ----------------------------------------------------------------- RENDER ---
PROBKI = 96
ROZDZIELCZOSC = (1920, 1080)
ZIARNO = 7

# ============================================================================
#  Od tego miejsca zwykle nie trzeba nic zmieniać.
# ============================================================================
SCENA = "Strzyzenie_Doodle"
UV = "UV_futro"
WYS_STOLU = 0.82
KEPKI = "Shorn_Hair_Tuft"
PRZEDROSTEK = "Kepki_"
rng = np.random.default_rng(ZIARNO)


def gladko(a, b, x):
    """Płynne przejście 0→1 między a i b."""
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def jednostkowe(v):
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)


def szum(P, skala, ziarno):
    """Gładki szum przestrzenny o wartościach ok. -1..1."""
    r = np.random.default_rng(ziarno)
    k, o = r.normal(size=(10, 3)) * skala, r.uniform(0, 6.283, 10)
    return np.sin(P @ k.T + o).sum(1) / 3.2


# ------------------------------------------------------------ dane i siatki ---
def wczytaj_baze():
    p = BAZA
    with open(p + ".json", encoding="utf-8") as f:
        opis = json.load(f)
    with open(p + ".bin", "rb") as f:
        dane = f.read()
    return opis, lambda d, n=1: np.frombuffer(dane, np.dtype(d[2]), d[1], d[0]).reshape(-1, n)


def okno():
    """Okno Blendera; przy uruchomieniu z dodatku lub licznika kontekst bywa pusty."""
    okna = bpy.context.window_manager.windows
    return bpy.context.window or (okna[0] if len(okna) else None)


def nowa_scena():
    """Czysta scena; usuwa tylko to, co ten skrypt zrobił poprzednio."""
    stara = bpy.data.scenes.get(SCENA)
    if stara:
        for o in list(stara.objects):
            bpy.data.objects.remove(o, do_unlink=True)
    sc = bpy.data.scenes.new(SCENA)
    if stara:
        for w in bpy.context.window_manager.windows:
            if w.scene == stara:
                w.scene = sc
        bpy.data.scenes.remove(stara)
        sc.name = SCENA
    if okno():
        okno().scene = sc
    return sc


def siatka(sc, nazwa, P, F, material):
    me = bpy.data.meshes.new(nazwa)
    me.from_pydata(P.tolist(), [], F.tolist())
    me.shade_smooth()
    me.materials.append(material)
    o = bpy.data.objects.new(nazwa, me)
    sc.collection.objects.link(o)
    return o


def material(nazwa, kolor, szorstkosc, sss=0.0, powloka=0.0, atrybut=None):
    m = bpy.data.materials.new(nazwa)
    m.diffuse_color = (*kolor[:3], 1)
    if m.node_tree is None:
        m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*kolor, 1)
    b.inputs["Roughness"].default_value = szorstkosc
    b.inputs["Subsurface Weight"].default_value = sss
    b.inputs["Subsurface Scale"].default_value = 0.01
    b.inputs["Coat Weight"].default_value = powloka
    b.inputs["Coat Roughness"].default_value = 0.05
    if atrybut:
        a = m.node_tree.nodes.new("ShaderNodeAttribute")
        a.attribute_name = atrybut
        m.node_tree.links.new(a.outputs["Color"], b.inputs["Base Color"])
    return m


# -------------------------------------------------------------------- maski ---
def policz_maski(P, N, opis, bin_, d):
    """Długość, gęstość, fala i kolor dla każdego wierzchołka bazy."""
    kosci = [k["n"] for k in opis["kosci"]]
    W = np.zeros((len(P), len(kosci)))
    np.put_along_axis(W, bin_(d["bi"], 4).astype(int), bin_(d["bw"], 4) / 255.0, 1)
    waga = lambda *n: sum(W[:, i] for i, k in enumerate(kosci) if k.startswith(n))
    uszy, ogon, zuchwa, glowa = waga("ucho"), waga("ogon"), waga("zuchwa", "jezyk"), waga("glowa")
    szyja, lapa = waga("szyja"), waga("lapa", "stopa")
    nogi = waga("ramie", "przed", "udo", "golen")
    tulow = np.clip(1 - uszy - ogon - zuchwa - glowa - szyja - lapa - nogi, 0, 1)

    x, y, z = P.T
    nos = np.array(opis["punkty"]["nos"])
    oczy = [np.array(o[:3]) for o in opis["oczy"]]
    d_nos = np.linalg.norm(P - nos, axis=1)
    d_oko = np.min([np.linalg.norm(P - o, axis=1) for o in oczy], 0)

    # kufa zaczyna się przed oczami; broda = jej dolne boki i żuchwa
    pysk = glowa * gladko(oczy[0][0] - .010, oczy[0][0] + .030, x)
    dol = gladko(nos[2] + .012, nos[2] - .030, z)
    czolo = glowa - pysk
    klatka = (tulow + szyja * .6) * gladko(-.02, .09, x) * gladko(.24, .34, z)

    D = DLUGOSC
    L = (tulow * D["tulow"] + szyja * D["szyja"] + nogi * D["nogi"] + ogon * D["ogon"] + uszy * D["uszy"]
         + czolo * D["czolo"] + pysk * (D["pysk"] * (1 - dol) + D["broda"] * dol) + zuchwa * D["broda"]
         + lapa * (D["lapy"] + (D["nogi"] - D["lapy"]) * gladko(.055, .125, z)))
    k = np.clip(klatka, 0, 1)
    L = L * (1 - k) + D["klatka"] * k
    # skracanie przy nosie i oczach, żeby nic ich nie zasłaniało
    k = gladko(.022, .085, d_nos)
    L = D["nos"] * (1 - k) + L * k
    k = gladko(.017, .050, d_oko)
    L = D["oczy"] * (1 - k) + L * k
    # grzbiet kufy i wewnętrzna strona uszu krótsze
    L *= 1 - .50 * uszy * gladko(.2, .8, -N[:, 1] * np.sign(y))
    L *= 1 - .35 * pysk * gladko(.030, .012, np.abs(y)) * gladko(.0, .02, z - nos[2])

    # wargi i wnętrze pyska są w bazie pomalowane na ciemno -> bez włosów
    skora = (bin_(d["k"], 3) / 255.0).max(1)
    G = gladko(.30, .55, skora)
    G *= gladko(.0135, .0165, d_oko) * gladko(.021, .027, d_nos)
    G *= np.where(z < .004, 0, 1)

    # fale rosną z długością; łapy, nos i okolice oczu zostają gładkie
    F = gladko(.010, .040, L) * (1 - .5 * czolo)
    C = np.clip(uszy * .95 + ogon * .75 + lapa * .60 + nogi * .52 + tulow * .55 + szyja * .38
                + czolo * .10 + pysk * .20 + zuchwa * .45 - .10 * klatka, 0, 1)
    C = np.clip(C + .55 * gladko(.045, .020, d_oko) + .35 * gladko(.075, .03, d_nos) * dol, 0, 1)
    return {"futro_dlugosc": np.clip((L - MIN_DLUGOSC) / (MAX_DLUGOSC - MIN_DLUGOSC), 0, 1),
            "futro_gestosc": G, "futro_fala": F, "futro_ciemne": C}


# -------------------------------------------------------- włosy-przewodnicy ---
def posadz_przewodniki(P, N, F, maski):
    """Równomiernie rozłożone nasady; gęściej tam, gdzie futro jest krótkie."""
    q = P[F]
    pole = np.linalg.norm(np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]), axis=1) / 2
    n = int(pole.sum() / ODSTEP_DROBNY ** 2 * 9)
    f = rng.choice(len(F), n, p=pole / pole.sum())
    a, b = np.sqrt(rng.random(n)), rng.random(n)
    bar = np.stack([1 - a, a * (1 - b), a * b], 1)
    R = (q[f] * bar[..., None]).sum(1)
    m = {k: (w[F[f]] * bar).sum(1) for k, w in maski.items()}
    dl = MIN_DLUGOSC + m["futro_dlugosc"] * (MAX_DLUGOSC - MIN_DLUGOSC)
    odst = ODSTEP_DROBNY + (ODSTEP_PRZEWODNIKOW - ODSTEP_DROBNY) * gladko(.010, .040, dl)
    kr, kubelki, wyb = ODSTEP_PRZEWODNIKOW, {}, []
    sasiedzi = [(i, j, k) for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1)]
    kom = np.floor(R / kr).astype(int).tolist()
    Rl = R.tolist()
    for i in np.nonzero(m["futro_gestosc"] > .25)[0]:
        c, p, r2 = kom[i], Rl[i], odst[i] ** 2
        if all((p[0] - s[0]) ** 2 + (p[1] - s[1]) ** 2 + (p[2] - s[2]) ** 2 > r2
               for o in sasiedzi for s in kubelki.get((c[0] + o[0], c[1] + o[1], c[2] + o[2]), ())):
            kubelki.setdefault(tuple(c), []).append(p)
            wyb.append(i)
    w = np.array(wyb)
    Nr = jednostkowe((N[F[f[w]]] * bar[w][..., None]).sum(1))
    return R[w], Nr, f[w], bar[w], dl[w], m["futro_fala"][w], float(pole.sum())


def kierunek_futra(R, Nr, opis, bin_):
    """Wygładzony kierunek czesania zapisany razem z bazą."""
    w = opis["wlosy"]
    co = 6
    p, g, u = bin_(w["p"], 3)[::co], bin_(w["g"], 3)[::co] / 127.0, bin_(w["u"])[::co, 0] / 255.0
    nr = bin_(w["nr"], 3)[::co] / 127.0
    kd = KDTree(len(p))
    for i, v in enumerate(p.tolist()):
        kd.insert(v, i)
    kd.balance()
    G, U = np.empty_like(R), np.empty(len(R))
    for i, r in enumerate(R.tolist()):
        j = np.array([e[1] for e in kd.find_n(r, 24)])
        zg = np.clip(nr[j] @ Nr[i], 0, 1) + 1e-3            # tylko ta sama strona ucha/nogi
        G[i] = (g[j] * zg[:, None]).sum(0)
        U[i] = (u[j] * zg).sum() / zg.sum()
    G -= Nr * (G * Nr).sum(1, keepdims=True)
    return jednostkowe(G), U


def uloz_przewodniki(R, Nr, dl, fala, G, U, wir, drzewo, punkty=13):
    n = len(R)
    # czoło czesane do góry i na boki, żeby nad oczami nie było przedziałka
    k = gladko(.095, .035, np.linalg.norm(R - wir, axis=1)) * gladko(wir[2] - .035, wir[2] - .010, R[:, 2])
    gora = np.stack([np.full(n, -.55), R[:, 1] * 9, np.ones(n)], 1)
    gora -= Nr * (gora * Nr).sum(1, keepdims=True)
    G = jednostkowe(G * (1 - k)[:, None] + jednostkowe(gora) * k[:, None])
    kat = np.radians(ROZRZUT_KIERUNKU) * rng.normal(size=n).clip(-1.8, 1.8) * (.35 + .65 * fala)
    B = np.cross(Nr, G)
    G = G * np.cos(kat)[:, None] + B * np.sin(kat)[:, None]
    B = np.cross(Nr, G)
    dl = dl * (1 + LOSOWA_DLUGOSC * rng.uniform(-1, 1, n))
    lift = np.clip(UNIESIENIE * (.45 + .9 * U) * (.55 + .45 * fala), .08, 1.2)
    lift += .45 * gladko(.085, .015, np.linalg.norm(R - wir, axis=1))
    # przednia krawędź uszu: włos ma ją zakryć, a nie odsłaniać
    lift += .30 * gladko(.3, .8, Nr[:, 0]) * (np.abs(R[:, 1]) > .095) * (R[:, 2] > wir[2] - .19) * (R[:, 2] < wir[2] + .03)
    faza = szum(R, 26, 3) * 1.9 + rng.uniform(-.55, .55, n)
    zwrot = np.where(szum(R, 12, 5) + rng.normal(size=n) * .18 > 0, 1, -1)
    p, out = R - Nr * .0006, [R - Nr * .0006]               # nasada lekko pod skórą
    t = np.linspace(0, 1, punkty)
    for i in range(1, punkty):
        s = (t[i] + t[i - 1]) / 2
        k = Nr * (lift * (1.25 - 1.05 * s))[:, None] + G * (.45 + .75 * s)
        k = k + np.array([0, 0, -1.0]) * (GRAWITACJA * s * (.3 + .7 * gladko(.01, .04, dl)))[:, None]
        p = p + jednostkowe(k) * (dl / (punkty - 1))[:, None]
        out.append(p)
    C = np.stack(out, 1)
    f = 2 * math.pi * (t[None] * dl[:, None]) / FALA_DLUGOSC + faza[:, None]
    amp = (FALA_SILA * dl * fala)[:, None] * gladko(0, .55, t)[None]
    C += (amp * (np.sin(f) - np.sin(faza)[:, None]) * zwrot[:, None])[..., None] * B[:, None]
    C += (amp * .55 * np.cos(f * .9 + 1.1))[..., None] * Nr[:, None]
    # nic nie może wchodzić w ciało
    for i in range(n):
        for j in range(1, punkty):
            v = Vector(C[i, j])
            q, nn, _, _ = drzewo.find_nearest(v, .03)
            if q is not None:
                h, chce = (v - q).dot(nn), .0012 + .0035 * t[j] * min(1, dl[i] / .03)
                if h < chce:
                    C[i, j] = v + nn * (chce - h)
    return C


# ----------------------------------------------------------- materiał włosa ---
def material_wlosa():
    m = bpy.data.materials.new("Futro_Doodle")
    m.diffuse_color = (.72, .44, .19, 1)                                  # kolor w podglądzie Solid
    if m.node_tree is None:
        m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    N.clear()
    wy, h = N.new("ShaderNodeOutputMaterial"), N.new("ShaderNodeBsdfHairPrincipled")
    h.model, h.parametrization = "CHIANG", "MELANIN"
    h.inputs["Melanin Redness"].default_value = MELANINA_RUDOSC
    h.inputs["Tint"].default_value = (*ODCIEN, 1)
    h.inputs["Roughness"].default_value = SZORSTKOSC
    h.inputs["Radial Roughness"].default_value = SZORSTKOSC_PROMIEN
    h.inputs["Coat"].default_value = 0.0
    h.inputs["Random Color"].default_value = LOSOWY_KOLOR
    h.inputs["Random Roughness"].default_value = LOSOWA_SZORSTKOSC
    a, i = N.new("ShaderNodeAttribute"), N.new("ShaderNodeHairInfo")
    a.attribute_name = "futro_ciemne"

    def zakres(we, do_a, do_b, z_b=1.0):
        r = N.new("ShaderNodeMapRange")
        L.new(we, r.inputs["Value"])
        for k, w in (("From Max", z_b), ("To Min", do_a), ("To Max", do_b)):
            r.inputs[k].default_value = w
        return r.outputs["Result"]
    mno = N.new("ShaderNodeMath")
    mno.operation = "MULTIPLY"
    L.new(zakres(a.outputs["Fac"], MELANINA_JASNA, MELANINA_CIEMNA), mno.inputs[0])
    L.new(zakres(i.outputs["Intercept"], MELANINA_NASADA, 1.0, .6), mno.inputs[1])
    L.new(mno.outputs[0], h.inputs["Melanin"])
    L.new(i.outputs["Random"], h.inputs["Random"])
    L.new(h.outputs[0], wy.inputs["Surface"])
    return m


# ---------------------------------------------- zgodność Blendera 4.x i 5.x ---
def wezly(m):
    if m.node_tree is None:
        m.use_nodes = True
    return m.node_tree


def wejscia_grupy(grupa):
    ident = {}
    for s in grupa.interface.items_tree:
        if s.item_type == "SOCKET" and s.in_out == "INPUT" and s.socket_type != "NodeSocketGeometry":
            ident.setdefault(s.name, s.identifier)
    return ident


def ustaw_wejscie(m, nazwa, w):
    """Wartość wejścia modyfikatora; ("atrybut", x) podpina atrybut."""
    ident = wejscia_grupy(m.node_group).get(nazwa)
    if ident is None:
        print("Pominięto nieznane wejście", nazwa, "w", m.node_group.name)
        return
    atr = isinstance(w, tuple) and len(w) == 2 and w[0] == "atrybut"
    if hasattr(m, "properties") and hasattr(m.properties, "inputs"):      # Blender 5.x
        we = getattr(m.properties.inputs, ident)
        if atr:
            we.type, we.attribute_name = "ATTRIBUTE", w[1]
        else:
            we.value = w
    elif atr:                                                              # Blender 4.x
        m[ident + "_use_attribute"] = True
        m[ident + "_attribute_name"] = w[1]
    else:
        m[ident] = w
    m.id_data.update_tag()


def modyfikator(o, nazwa, grupa, **wart):
    m = o.modifiers.new(nazwa, "NODES")
    m.node_group = grupa
    for k, w in wart.items():
        ustaw_wejscie(m, k.replace("_", " "), w)
    return m


def grupy_wlosow():
    """Wczytuje wbudowane w Blendera węzły do włosów."""
    nazwy = ["Interpolate Hair Curves", "Clump Hair Curves", "Curl Hair Curves", "Hair Curves Noise",
             "Frizz Hair Curves", "Set Hair Curve Profile"]
    for korzen, _, pliki in os.walk(os.path.join(bpy.utils.resource_path("LOCAL"), "datafiles", "assets")):
        for p in pliki:
            brak = [n for n in nazwy if n not in bpy.data.node_groups]
            if brak and p.endswith(".blend") and "hair" in p.lower():
                with bpy.data.libraries.load(os.path.join(korzen, p), link=False) as (zr, cel):
                    cel.node_groups = [n for n in brak if n in zr.node_groups]
    brak = [n for n in nazwy if n not in bpy.data.node_groups]
    if brak:
        raise RuntimeError("Ta instalacja Blendera nie ma węzłów włosów: " + ", ".join(brak))
    return {n: bpy.data.node_groups[n] for n in nazwy}


# --------------------------------------------------------------- Geometry Nodes ---
class Drzewo:
    """Skrót do budowania węzłów: d("Typ", {wejście: wartość lub gniazdo}, własność=...)."""

    def __init__(self, nazwa, wejscia):
        stare = bpy.data.node_groups.get(nazwa)
        if stare:
            bpy.data.node_groups.remove(stare)
        self.g = bpy.data.node_groups.new(nazwa, "GeometryNodeTree")
        if hasattr(self.g, "is_modifier"):
            self.g.is_modifier = True
        i = self.g.interface
        i.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
        for n, typ, dom in wejscia:
            s = i.new_socket(n, in_out="INPUT", socket_type="NodeSocket" + typ)
            if dom is not None:
                s.default_value = dom
        i.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
        self.x = 0
        self.we = self.wezel("NodeGroupInput")
        self.wy = self.g.nodes.new("NodeGroupOutput")

    def wezel(self, typ, **wl):
        n = self.g.nodes.new(typ)
        self.x += 190
        n.location = (self.x, -((self.x // 190) % 4) * 170)
        for k, w in wl.items():
            setattr(n, k, w)
        return n

    def podlacz(self, w, gniazdo):
        if isinstance(w, bpy.types.NodeSocket):
            self.g.links.new(w, gniazdo)
        else:
            gniazdo.default_value = w

    def __call__(self, typ, we=None, wy=0, **wl):
        n = self.wezel(typ, **wl)
        wlaczone = [s for s in n.inputs if s.enabled]
        for k, w in (we or {}).items():
            self.podlacz(w, wlaczone[k] if isinstance(k, int) else next(s for s in wlaczone if s.name == k))
        wlaczone = [s for s in n.outputs if s.enabled]
        return wlaczone[wy] if isinstance(wy, int) else next(s for s in wlaczone if s.name == wy)

    def mat(self, op, a, b=0.0, c=None):
        we = {0: a, 1: b}
        if c is not None:
            we[2] = c
        n = self.wezel("ShaderNodeMath", operation=op)
        for k, w in we.items():
            if k < len(n.inputs):
                self.podlacz(w, n.inputs[k])
        return n.outputs[0]

    def atr(self, nazwa, typ="FLOAT"):
        return self("GeometryNodeInputNamedAttribute", {"Name": nazwa}, "Attribute", data_type=typ)

    def zapisz(self, geo, nazwa, wart, typ="FLOAT", dom="POINT"):
        return self("GeometryNodeStoreNamedAttribute", {"Geometry": geo, "Name": nazwa, "Value": wart}, data_type=typ, domain=dom)


def grupa_maski():
    """Siatka psa: pamięta, gdzie i na jaką długość przejechała maszynka."""
    d = Drzewo("Maska strzyżenia", [("Maszynka", "Object", None), ("Promień", "Float", PROMIEN_CIECIA),
                                    ("Wysokość", "Float", WYSOKOSC_CIECIA), ("Miękki brzeg", "Float", MIEKKI_BRZEG)])
    pies = d.we.outputs["Geometry"]
    start = d.zapisz(d.zapisz(pies, "maska_ciecia", 0.0), "dlugosc_ciecia", 1.0)
    sin, sout = d.wezel("GeometryNodeSimulationInput"), d.wezel("GeometryNodeSimulationOutput")
    sin.pair_with_output(sout)
    d.podlacz(start, sin.inputs["Geometry"])
    geo = sin.outputs["Geometry"]
    # stan pochodzi z poprzedniej klatki, ale kształt psa z bieżącej (pies może być animowany)
    nr = d("GeometryNodeInputIndex")
    poz = d("GeometryNodeSampleIndex", {"Geometry": pies, "Value": d("GeometryNodeInputPosition"), "Index": nr},
            data_type="FLOAT_VECTOR", domain="POINT")
    geo = d("GeometryNodeSetPosition", {"Geometry": geo, "Position": poz})
    masz = d("GeometryNodeObjectInfo", {"Object": d.we.outputs["Maszynka"]}, "Geometry", transform_space="RELATIVE")
    odl = d("GeometryNodeProximity", {0: masz}, "Distance", target_element="FACES")
    # 1 pod ostrzem, łagodnie do 0 na granicy promienia; powyżej promienia dokładnie 0
    R = d.we.outputs["Promień"]
    sila = d("ShaderNodeMapRange", {"Value": odl, "From Min": R, "To Min": 0.0, "To Max": 1.0,
                                    "From Max": d.mat("MULTIPLY", R, d.mat("SUBTRACT", 1.0, d.we.outputs["Miękki brzeg"]))},
             interpolation_type="SMOOTHSTEP")
    m0, l0 = d.atr("maska_ciecia"), d.atr("dlugosc_ciecia")
    dosiega = d("FunctionNodeCompare", {0: odl, 1: R}, operation="LESS_THAN", data_type="FLOAT")
    # na brzegu włos zostaje trochę dłuższy, żeby ślad nie był wycięty jak od linijki
    dl = d.mat("ADD", d.we.outputs["Wysokość"], d.mat("MULTIPLY", d.mat("SUBTRACT", 1.0, sila), 0.030))
    l1 = d("GeometryNodeSwitch", {"Switch": dosiega, "False": l0, "True": d.mat("MINIMUM", l0, dl)}, input_type="FLOAT")
    m1 = d.mat("MAXIMUM", m0, sila)
    geo = d("GeometryNodeStoreNamedAttribute", {"Geometry": geo, "Name": "swiezo_sciete", "Value": d.mat("SUBTRACT", m1, m0)},
            data_type="FLOAT", domain="POINT")
    # obie wartości liczone są ze starego stanu, więc najpierw długość, potem maska
    geo = d.zapisz(geo, "dlugosc_ciecia", l1)
    geo = d.zapisz(geo, "maska_ciecia", m1)
    d.podlacz(geo, sout.inputs["Geometry"])
    stan = sout.outputs["Geometry"]
    wez = lambda n: d("GeometryNodeSampleIndex", {"Geometry": stan, "Value": d.atr(n), "Index": d("GeometryNodeInputIndex")},
                      data_type="FLOAT", domain="POINT")
    wynik = pies
    for n in ("maska_ciecia", "dlugosc_ciecia", "swiezo_sciete"):
        wynik = d.zapisz(wynik, n, wez(n))
    kol = d("ShaderNodeMix", {"Factor": d.atr("maska_ciecia"), "A": (.03, .03, .03, 1), "B": (1., .10, .02, 1)}, data_type="RGBA")
    wynik = d.zapisz(wynik, "Maska_Ciecia", kol, typ="FLOAT_COLOR")
    d.podlacz(wynik, d.wy.inputs["Geometry"])
    return d.g


def grupa_ukladu():
    """Zapisuje włosy sprzed zebrania w kosmyki: tak układa się krótko ścięta sierść."""
    d = Drzewo("Luźny układ", [])
    geo = d.zapisz(d.we.outputs["Geometry"], "luzna_pozycja", d("GeometryNodeInputPosition"), typ="FLOAT_VECTOR")
    d.podlacz(geo, d.wy.inputs["Geometry"])
    return d.g


def grupa_strzyzenia():
    """Bierze gotowe futro i skraca każdy włos do długości zapisanej na skórze pod nasadą."""
    d = Drzewo("Strzyżenie", [("Futro", "Object", None), ("Pies", "Object", None), ("Nierówność", "Float", .10)])
    futro = d("GeometryNodeObjectInfo", {"Object": d.we.outputs["Futro"]}, "Geometry", transform_space="RELATIVE")
    pies = d("GeometryNodeObjectInfo", {"Object": d.we.outputs["Pies"]}, "Geometry", transform_space="RELATIVE")
    nr = d("GeometryNodeInputIndex")
    nasada = d("GeometryNodePointsOfCurve", {"Curve Index": nr, "Sort Index": 0}, "Point Index")
    p0 = d("GeometryNodeFieldAtIndex", {"Index": nasada, "Value": d("GeometryNodeInputPosition")}, domain="POINT", data_type="FLOAT_VECTOR")
    cel = d("GeometryNodeSampleNearestSurface", {"Mesh": pies, "Value": d.atr("dlugosc_ciecia"), "Sample Position": p0},
            "Value", data_type="FLOAT")
    los = d("FunctionNodeRandomValue", {"Min": d.mat("SUBTRACT", 1.0, d.we.outputs["Nierówność"]),
                                        "Max": d.mat("ADD", 1.0, d.we.outputs["Nierówność"]), "ID": nr}, data_type="FLOAT")
    dl = d("GeometryNodeSplineLength", wy="Length")
    # część włosa, która zostaje: 1 = nieścięty
    zostaje = d.mat("MINIMUM", 1.0, d.mat("DIVIDE", d.mat("MULTIPLY", cel, los), d.mat("MAXIMUM", dl, .0001)))
    futro = d.zapisz(futro, "zostaje", zostaje, dom="CURVE")
    # krótki włos nie trzyma się już w kosmyku, tylko stoi równo jak plusz
    luz = d("ShaderNodeMapRange", {"Value": d.atr("zostaje"), "From Min": .85, "From Max": .35, "To Min": 0.0, "To Max": 1.0})
    poz = d("ShaderNodeMix", {"Factor": luz, "A": d("GeometryNodeInputPosition"), "B": d.atr("luzna_pozycja", "FLOAT_VECTOR")},
            data_type="VECTOR")
    futro = d("GeometryNodeSetPosition", {"Geometry": futro, "Position": poz})
    skroc = d("FunctionNodeCompare", {0: d.atr("zostaje"), 1: .999}, operation="LESS_THAN", data_type="FLOAT")
    n = d.wezel("GeometryNodeTrimCurve", mode="FACTOR")
    we = {s.name: s for s in n.inputs if s.enabled}
    d.podlacz(futro, we["Curve"])
    d.podlacz(skroc, we["Selection"])
    d.podlacz(0.0, we["Start"])
    d.podlacz(d.atr("zostaje"), we["End"])
    d.podlacz(n.outputs["Curve"], d.wy.inputs["Geometry"])
    return d.g


def dodaj_modyfikatory(o, skora, ile, pole):
    g = grupy_wlosow()
    m = modyfikator(o, "1 Pasma potomne", g["Interpolate Hair Curves"], Part_by_Mesh_Islands=False, Follow_Surface_Normal=False, Interpolation_Guides=3, Density=DZIECI_RENDER * ile / pole,
                Density_Mask=("atrybut", "futro_gestosc"), Viewport_Amount=DZIECI_PODGLAD / DZIECI_RENDER, Seed=ZIARNO)
    we = wejscia_grupy(m.node_group)
    if "Surface" in we:                                                    # Blender 4.x: skórę wskazuje się wprost
        ustaw_wejscie(m, "Surface", skora)
        ustaw_wejscie(m, "Surface UV Map", ("atrybut", UV))
    if "Poisson Disk Distribution" in we:
        ustaw_wejscie(m, "Poisson Disk Distribution", False)
    modyfikator(o, "Zapamiętaj luźny układ", grupa_ukladu())
    modyfikator(o, "2 Kosmyki (Clump)", g["Clump Hair Curves"], Factor=KEPKI_SILA, Shape=KEPKI_KSZTALT,
                Tip_Spread=KEPKI_ROZWARCIE, Existing_Guide_Map=True)
    modyfikator(o, "3 Loki (Curl)", g["Curl Hair Curves"], Factor=("atrybut", "futro_fala"), Radius=LOK_PROMIEN,
                Frequency=LOK_CZESTOTLIWOSC, Curl_Start=.15, Factor_Start=.2, Factor_End=1.0, Random_Offset=.8,
                Existing_Guide_Map=True)
    # Preserve Length wyłączone: powyżej ok. 16 mln punktów ten węzeł rozrzuca włosy po scenie
    modyfikator(o, "4 Nierówności (Noise)", g["Hair Curves Noise"], Factor=("atrybut", "futro_fala"), Distance=SZUM_SILA,
                Shape=.5, Scale=SZUM_SKALA, Scale_along_Curve=.8, Offset_per_Curve=.15, Preserve_Length=False)
    modyfikator(o, "5 Puch (Frizz)", g["Frizz Hair Curves"], Factor=("atrybut", "futro_fala"), Distance=PUCH_SILA, Shape=.6,
                Preserve_Length=False)
    modyfikator(o, "6 Grubość włosa", g["Set Hair Curve Profile"], Replace_Radius=True, Radius=SREDNICA_NASADA / 2, Shape=.35,
                Factor_Min=SREDNICA_KONCOWKA / SREDNICA_NASADA, Factor_Max=1.0)


# ---------------------------------------------------------- stół, maszynka, kępki ---
def bryla(sc, nazwa, mat, pudla, zaokr=0.004, rodzic=None):
    """Jeden obiekt z kilku zaokrąglonych pudełek (x0,y0,z0,x1,y1,z1)."""
    P, F = [], []
    for x0, y0, z0, x1, y1, z1 in pudla:
        b = len(P)
        P += [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
        F += [tuple(b + i for i in f) for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
    me = bpy.data.meshes.new(nazwa)
    me.from_pydata(P, [], F)
    me.materials.append(mat)
    o = bpy.data.objects.new(nazwa, me)
    sc.collection.objects.link(o)
    if zaokr:
        m = o.modifiers.new("Zaokrąglenie", "BEVEL")
        m.width, m.segments, m.limit_method = zaokr, 3, "ANGLE"
    o.parent = rodzic
    return o


def kolizja(o, tarcie, klejenie, tlum=.85):
    o.modifiers.new("Kolizja", "COLLISION")
    c = o.collision
    c.use, c.damping_factor, c.friction_factor, c.stickiness = True, tlum, tarcie, klejenie
    c.damping_random, c.friction_random, c.thickness_outer = .10, .08, .004
    return o


def zbuduj_maszynke(sc):
    """Clipper_Brush = kula, od której liczy się odległość; reszta to wygląd."""
    n, k = 16, 8
    P = [(0, 0, -.004)] + [(.004 * math.sin(math.pi * i / k) * math.cos(2 * math.pi * j / n),
         .004 * math.sin(math.pi * i / k) * math.sin(2 * math.pi * j / n), -.004 * math.cos(math.pi * i / k))
         for i in range(1, k) for j in range(n)] + [(0, 0, .004)]
    F = [(0, 1 + (j + 1) % n, 1 + j) for j in range(n)]
    F += [(1 + i * n + j, 1 + i * n + (j + 1) % n, 1 + (i + 1) * n + (j + 1) % n, 1 + (i + 1) * n + j) for i in range(k - 2) for j in range(n)]
    F += [(len(P) - 1, len(P) - 1 - n + j, len(P) - 1 - n + (j + 1) % n) for j in range(n)]
    me = bpy.data.meshes.new("Clipper_Brush")
    me.from_pydata(P, [], F)
    kula = bpy.data.objects.new("Clipper_Brush", me)
    sc.collection.objects.link(kula)
    kula.display_type, kula.hide_render, kula.rotation_mode = "WIRE", True, "QUATERNION"
    czern = material("Maszynka_Korpus", (.016, .028, .07), .28, powloka=.6)
    stal = material("Maszynka_Stal", (.62, .63, .65), .22)
    wezly(stal).nodes["Principled BSDF"].inputs["Metallic"].default_value = 1
    guma = material("Maszynka_Guma", (.012, .012, .013), .7)
    # +X = kierunek strzyżenia, +Z = od skóry na zewnątrz; ostrze leży przy początku układu
    kat = Matrix.Rotation(math.radians(-24), 4, "Y")
    pierscienie = [(-.026, .021, .010), (-.034, .023, .015), (-.060, .022, .017), (-.100, .019, .016), (-.140, .021, .018), (-.166, .019, .016), (-.174, .012, .010)]
    P, F, m = [], [], 24
    for x, a, b in pierscienie:
        for j in range(m):
            t = 2 * math.pi * j / m
            c, s = math.cos(t), math.sin(t)
            P.append(kat @ Vector((x, a * math.copysign(abs(c) ** .62, c), .016 + b * math.copysign(abs(s) ** .62, s))))
    for i in range(len(pierscienie) - 1):
        F += [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for j in range(m)]
    F += [tuple(range(m))[::-1], tuple(range(len(P) - m, len(P)))]
    me = bpy.data.meshes.new("Maszynka_Korpus")
    me.from_pydata([tuple(p) for p in P], [], F)
    me.shade_smooth()
    me.materials.append(czern)
    o = bpy.data.objects.new("Maszynka_Korpus", me)
    sc.collection.objects.link(o)
    o.parent = kula
    zeby = [(-.004, y, .0005, .012, y + .0011, .0030) for y in np.arange(-.022, .0215, .0021)]
    o = bryla(sc, "Maszynka_Ostrze", stal, [(-.034, -.0225, .0005, -.003, .0225, .0075), (-.030, -.019, .0075, -.008, .019, .0115)] + zeby, .0003, kula)
    o = bryla(sc, "Maszynka_Wlacznik", guma, [(-.095, -.006, .031, -.068, .006, .036)], .002, kula)
    o.matrix_local = kat
    return kula


def kepki_wlosow(sc, mat, ile=9):
    """Kolekcja małych, skręconych kępek ściętej sierści."""
    kol = bpy.data.collections.get(KEPKI) or bpy.data.collections.new(KEPKI)
    for o in list(kol.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    r = np.random.default_rng(ZIARNO + 5)
    for q in range(ile):
        n, k = int(r.integers(110, 240)), 9
        dl = r.uniform(.026, .052)
        s = np.linspace(0, 1, k)[None]
        faza, skret = r.uniform(0, 6.28), r.uniform(.8, 1.5) * r.choice([-1, 1])
        # wspólna, zwijająca się oś kępki
        kat = faza + skret * 2.6 * s
        os_ = np.stack([np.cumsum(np.cos(kat), 1), np.cumsum(np.sin(kat), 1), 1.3 * np.sin(s * 5 + faza)], -1) * dl / k
        b = r.normal(size=(n, 1, 3)) * np.array([.0032, .0032, .0022])
        w = r.normal(size=(n, 1, 3)) * .0045
        L = r.uniform(.55, 1.0, (n, 1))[..., None]
        C = os_ * L + b * (1 - .55 * np.sin(s * math.pi))[..., None] + w * (s ** 2)[..., None]
        C += .0011 * np.sin(s[..., None] * r.uniform(6, 14, (n, 1, 3)) + r.uniform(0, 6.28, (n, 1, 3)))
        C -= C.reshape(-1, 3).mean(0)
        o = krzywe("%s.%03d" % (KEPKI, q + 1), C, mat)
        pr = (SREDNICA_NASADA / 2 * (1 - s) + SREDNICA_KONCOWKA / 2 * s) * .8
        ustaw_atrybut(o.data, "radius", "FLOAT", "POINT", np.repeat(pr, n, 0))
        ustaw_atrybut(o.data, "futro_ciemne", "FLOAT", "CURVE", np.full(n, r.uniform(.15, .6)))
        kol.objects.link(o)
    return kol


def krzywe(nazwa, C, mat):
    n, k = C.shape[:2]
    hc = bpy.data.hair_curves.new(nazwa)
    hc.add_curves([k] * n)
    if hasattr(hc, "set_types"):
        hc.set_types(type="CATMULL_ROM")
    hc.attributes["position"].data.foreach_set("vector", C.astype(np.float32).ravel())
    hc.materials.append(mat)
    return bpy.data.objects.new(nazwa, hc)


def ustaw_atrybut(dane, nazwa, typ, dom, w):
    a = dane.attributes.get(nazwa) or dane.attributes.new(nazwa, typ, dom)
    a.data.foreach_set("vector" if typ in ("FLOAT2", "FLOAT_VECTOR") else "value", np.asarray(w, np.float32).ravel())


# ------------------------------------------------------ cząsteczki: spadająca sierść ---
class Strzyzenie:
    """Liczy ściętą powierzchnię tak samo jak węzły i dodaje kępki tam, gdzie coś ubyło."""

    def __init__(self, sc, na_zywo=False):
        self.sc, self.na_zywo = sc, na_zywo
        self.baza, self.kula, self.em = (sc.objects.get(n) for n in ("Pies_Baza", "Clipper_Brush", "Emiter_Sierci"))
        me = self.baza.data
        P = np.empty(len(me.vertices) * 3, np.float32)
        me.vertices.foreach_get("co", P)
        M = np.array(self.baza.matrix_world)
        self.P = P.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
        pole = np.zeros(len(self.P))
        me.calc_loop_triangles()
        T = np.empty(len(me.loop_triangles) * 3, np.int32)
        me.loop_triangles.foreach_get("vertices", T)
        T = T.reshape(-1, 3)
        q = self.P[T]
        a = np.linalg.norm(np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]), axis=1) / 6
        for i in range(3):
            np.add.at(pole, T[:, i], a)
        g = self.baza.vertex_groups.get("futro_gestosc")                    # nos i oczy nie mają sierści
        if g:
            w = np.zeros(len(self.P))
            for v in me.vertices:
                for e in v.groups:
                    if e.group == g.index:
                        w[v.index] = e.weight
            pole *= w
        self.pole, self.maska = pole, np.zeros(len(self.P))
        self.zebrane, self.poczatek, self.nr = 0.0, None, len(self.em.particle_systems)

    def klatka(self, f, miejsce):
        """Dolicza ruch maszynki w klatce f; co ODCINEK klatek wypuszcza kępki."""
        R = self.sc.get("groomer_promien", PROMIEN_CIECIA)
        d = np.linalg.norm(self.P - np.array(miejsce), axis=1) - .004
        sila = np.clip((R - d) / (R * MIEKKI_BRZEG), 0, 1)
        nowe = np.maximum(self.maska, sila * sila * (3 - 2 * sila))
        self.zebrane += float(((nowe - self.maska) * self.pole).sum())
        self.maska = nowe
        if self.poczatek is None:
            self.poczatek = f
        if f - self.poczatek + 1 >= ODCINEK:
            self.wypusc(f)

    def wypusc(self, f):
        n = int(round(self.zebrane * 100 * KEPEK_NA_DM2))
        if n > 0:
            # na żywo emiter musi zacząć od następnej klatki: cząsteczek nie da się dodać do przeszłości
            od = f + 1 if self.na_zywo else self.poczatek
            dodaj_emiter(self.em, self.nr, od, od + ODCINEK, n)
            self.nr += 1
            self.zebrane = 0.0
        self.poczatek = None


def dodaj_emiter(em, nr, od, do, ile):
    """Klasyczny system cząsteczek: Emitter + Newtonian + instancje kolekcji."""
    m = em.modifiers.new("%s%03d" % (PRZEDROSTEK, nr), "PARTICLE_SYSTEM")
    ps = m.particle_system
    ps.seed = ZIARNO + nr * 17
    s = ps.settings
    s.name = m.name
    s.type, s.count, s.frame_start, s.frame_end = "EMITTER", ile, od, do
    s.lifetime, s.lifetime_random = ZYCIE, .1
    s.emit_from, s.distribution = "FACE", "RAND"
    s.use_dead = ZOSTAJA_PO_ZYCIU
    # prędkość: od maszynki, z odrobiną chaosu
    s.normal_factor, s.factor_random, s.object_factor = ODPYCHANIE, .22, .10
    # obrót
    s.use_rotations, s.use_dynamic_rotation = True, True
    s.rotation_mode, s.rotation_factor_random, s.phase_factor_random = "OB_X", 1.0, 2.0
    s.angular_velocity_mode, s.angular_velocity_factor = "RAND", 4.0
    # fizyka Newtona; opór powietrza sprawia, że sierść szybuje, a nie spada jak kamień
    s.physics_type, s.integrator, s.subframes = "NEWTON", "MIDPOINT", 3
    s.mass, s.damping, s.drag_factor, s.brownian_factor = .002, TLUMIENIE, .0025, .004
    s.effector_weights.gravity = 1.0
    # wygląd
    s.render_type = "COLLECTION"
    s.instance_collection = bpy.data.collections[KEPKI]
    s.use_collection_pick_random, s.use_rotation_instance = True, True
    s.particle_size, s.size_random = 1.0, .45
    s.display_size = .01
    return ps


def usun_kepki(em):
    for m in list(em.modifiers):
        if m.type == "PARTICLE_SYSTEM":
            s = m.particle_system.settings
            em.modifiers.remove(m)
            if s.users == 0:
                bpy.data.particles.remove(s)


def tor_maszynki(kula):
    """Położenie maszynki w dowolnej klatce, prosto z krzywych animacji."""
    ad = kula.animation_data
    if not ad or not ad.action:
        stoi = tuple(kula.location)
        return lambda f: stoi
    if hasattr(ad.action, "fcurves"):                                      # Blender 4.x
        krz = ad.action.fcurves
    else:                                                                  # Blender 5.x
        krz = ad.action.layers[0].strips[0].channelbag(ad.action_slot).fcurves
    osie = [krz.find("location", index=i) for i in range(3)]
    return lambda f: [k.evaluate(f) for k in osie]


def przelicz_kepki(sc):
    """Odczytuje ruch maszynki z klatek kluczowych i tworzy wszystkie emitery od nowa."""
    st = Strzyzenie(sc)
    usun_kepki(st.em)
    st.nr = 0
    koniec, tor = sc.get("groomer_koniec", 1), tor_maszynki(st.kula)
    for f in range(sc.frame_start, koniec + 1):
        st.klatka(f, tor(f))
    st.wypusc(koniec)
    print("EMITERY", st.nr, "| KĘPKI", sum(p.settings.count for p in st.em.particle_systems))


# ------------------------------------------------------------- ruch maszynki ---
def ustaw_maszynke(kula, punkt, normalna, kierunek, odstep):
    n = Vector(normalna).normalized()
    x = Vector(kierunek) - n * Vector(kierunek).dot(n)
    if x.length < 1e-5:
        x = n.orthogonal()
    x.normalize()
    q = Matrix((x, n.cross(x), n)).transposed().to_quaternion()
    if kula.rotation_quaternion.dot(q) < 0:
        q.negate()
    kula.location, kula.rotation_quaternion = Vector(punkt) + n * odstep, q


def klucz(kula, f):
    kula.keyframe_insert("location", frame=f)
    kula.keyframe_insert("rotation_quaternion", frame=f)


def drzewo_psa(baza):
    me = baza.data
    M = baza.matrix_world
    return BVHTree.FromPolygons([M @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])


def gotowe_ruchy(sc):
    """Pięć pociągnięć maszynką po boku psa, od karku do biodra."""
    baza, kula = sc.objects["Pies_Baza"], sc.objects["Clipper_Brush"]
    kula.animation_data_clear()
    bvh = drzewo_psa(baza)
    r = [baza.matrix_world @ v.co for v in baza.data.vertices]
    z0, z1 = min(v.z for v in r), max(v.z for v in r)
    r = [v.x for v in r if v.z > z0 + .15 * (z1 - z0)]                         # bez leżącego ogona
    x0, x1 = min(r), max(r)
    X, Z = lambda a: x0 + (x1 - x0) * a, lambda a: z0 + (z1 - z0) * a
    f, odstep = 12, .012
    # (początek, koniec) w ułamkach długości i wysokości psa, dla siedzącego doodle
    for (ax, az), (bx, bz) in (((.50, .69), (.24, .45)), ((.55, .62), (.19, .36)), ((.57, .54), (.15, .28)),
                                 ((.56, .46), (.34, .32)), ((.50, .37), (.17, .20))):
        a, b = Vector((X(ax), 0, Z(az))), Vector((X(bx), 0, Z(bz)))
        traf = []
        for i in range(8):
            p = a.lerp(b, i / 7)
            h = bvh.ray_cast(Vector((p.x, 2, p.z)), Vector((0, -1, 0)))
            if h[0]:
                traf.append(h[:2])
        if len(traf) < 3:
            continue
        kier = traf[-1][0] - traf[0][0]
        ustaw_maszynke(kula, traf[0][0], traf[0][1], kier, .13)              # dojazd
        klucz(kula, f - 7)
        for i, (p, n) in enumerate(traf):
            nn = sum((traf[j][1] for j in range(max(0, i - 1), min(len(traf), i + 2))), Vector())
            ustaw_maszynke(kula, p, nn, kier, odstep)
            klucz(kula, f + i * 3)
        f += 21
        ustaw_maszynke(kula, traf[-1][0], traf[-1][1], kier, .13)            # odjazd
        klucz(kula, f + 5)
        f += 16
    sc["groomer_koniec"] = f - 8
    sc.frame_end = f + 130
    przelicz_kepki(sc)


# ---------------------------------------------------------------- panel i mysz ---
def modyfikator_maski(sc):
    return sc.objects["Pies_Baza"].modifiers["Maska strzyżenia"]


def zmien_nastawy(self, _):
    sc = self
    if sc.objects.get("Pies_Baza"):
        sc["groomer_promien"] = sc.groomer_r
        ustaw_wejscie(modyfikator_maski(sc), "Promień", sc.groomer_r)
        ustaw_wejscie(modyfikator_maski(sc), "Wysokość", sc.groomer_wys)


class GROOMER_OT_strzyz(bpy.types.Operator):
    """Prowadź maszynkę kursorem; lewy przycisk strzyże, Ctrl+kółko zmienia nasadkę, Esc kończy"""
    bl_idname, bl_label, bl_options = "groomer.strzyz", "Strzyż myszą", {"REGISTER"}

    @classmethod
    def poll(cls, k):
        return k.area and k.area.type == "VIEW_3D" and k.scene.objects.get("Clipper_Brush")

    def invoke(self, k, e):
        self.sc, self.region, self.rv3d = k.scene, k.region, k.space_data.region_3d
        if k.region.type != "WINDOW":                                        # uruchomione z panelu bocznego
            self.region = next(r for r in k.area.regions if r.type == "WINDOW")
        self.obszar, self.kula = k.area, self.sc.objects["Clipper_Brush"]
        k.window.cursor_modal_set("CROSSHAIR")
        self.bvh = drzewo_psa(self.sc.objects["Pies_Baza"])
        # nowe ruchy dopisują się po poprzednich
        start = max(self.sc.frame_start, self.sc.get("groomer_koniec", 0))
        self.st = Strzyzenie(self.sc, na_zywo=True)
        tor = tor_maszynki(self.kula)
        for f in range(self.sc.frame_start, start + 1):
            self.st.klatka(f, tor(f))
        self.sc.frame_set(start)
        self.st.poczatek, self.st.zebrane = None, 0.0
        self.mysz, self.lewy, self.kier = (e.mouse_x, e.mouse_y), False, Vector((-1, 0, 0))
        self.poprz = None
        self.sc.frame_end = start + 5000
        self.licznik = k.window_manager.event_timer_add(1 / 24, window=k.window)
        k.window_manager.modal_handler_add(self)
        self.napis(k)
        return {"RUNNING_MODAL"}

    def napis(self, k):
        self.obszar.header_text_set("Lewy przycisk: strzyż   |   Ctrl+kółko: nasadka %.0f mm   |   Esc: koniec" % (self.sc.groomer_wys * 1000))

    def modal(self, k, e):
        if e.type in {"ESC", "RIGHTMOUSE"} and e.value == "PRESS":
            return self.koniec(k)
        if e.type == "MOUSEMOVE":
            self.mysz = (e.mouse_x, e.mouse_y)
        elif e.type == "LEFTMOUSE":
            self.lewy = e.value == "PRESS"
        elif e.ctrl and e.type in {"WHEELUPMOUSE", "WHEELDOWNMOUSE"}:
            self.sc.groomer_wys += .002 if e.type == "WHEELUPMOUSE" else -.002
            self.napis(k)
        elif e.type == "TIMER":
            self.krok()
        else:
            return {"PASS_THROUGH"}                                          # obracanie i przybliżanie widoku działa
        return {"RUNNING_MODAL"}

    def krok(self):
        from bpy_extras import view3d_utils as v3
        m = (self.mysz[0] - self.region.x, self.mysz[1] - self.region.y)
        o, d = v3.region_2d_to_origin_3d(self.region, self.rv3d, m), v3.region_2d_to_vector_3d(self.region, self.rv3d, m)
        p, n, _, _ = self.bvh.ray_cast(o, d)
        f = self.sc.frame_current + 1
        if p:
            if n.dot(d) > 0:
                n = -n
            if self.poprz and (p - self.poprz).length > .002:
                self.kier = self.kier.lerp((p - self.poprz).normalized(), .35)
            self.poprz = p.copy()
            ustaw_maszynke(self.kula, p, n, self.kier, .012 if self.lewy else self.sc.groomer_r + .06)
        klucz(self.kula, f)
        self.sc.frame_set(f)
        self.st.klatka(f, self.kula.location)
        self.sc["groomer_koniec"] = f

    def koniec(self, k):
        k.window_manager.event_timer_remove(self.licznik)
        k.window.cursor_modal_restore()
        self.obszar.header_text_set(None)
        self.st.wypusc(self.sc.frame_current)
        self.sc.frame_end = self.sc.frame_current + 130
        return {"FINISHED"}


class GROOMER_OT_ruchy(bpy.types.Operator):
    """Przykładowa animacja: maszynka strzyże bok psa"""
    bl_idname, bl_label, bl_options = "groomer.ruchy", "Gotowe ruchy", {"REGISTER", "UNDO"}

    def execute(self, k):
        gotowe_ruchy(k.scene)
        k.scene.frame_set(k.scene.frame_start)
        return {"FINISHED"}


class GROOMER_OT_od_nowa(bpy.types.Operator):
    """Usuwa ruchy maszynki i ściętą sierść"""
    bl_idname, bl_label, bl_options = "groomer.od_nowa", "Zacznij od nowa", {"REGISTER", "UNDO"}

    def execute(self, k):
        sc = k.scene
        sc.objects["Clipper_Brush"].animation_data_clear()
        sc.objects["Clipper_Brush"].location = (.5, .6, .6)
        usun_kepki(sc.objects["Emiter_Sierci"])
        sc["groomer_koniec"] = 1
        sc.frame_set(sc.frame_start)
        return {"FINISHED"}


class GROOMER_PT_panel(bpy.types.Panel):
    bl_label, bl_idname = "Strzyżenie", "GROOMER_PT_panel"
    bl_space_type, bl_region_type, bl_category = "VIEW_3D", "UI", "Groomer"

    def draw(self, k):
        u, sc = self.layout, k.scene
        if not sc.objects.get("Clipper_Brush"):
            u.label(text="Przełącz się na scenę " + SCENA)
            return
        u.operator_context = "INVOKE_DEFAULT"
        u.operator("groomer.strzyz", icon="SCULPTMODE_HLT")
        u.prop(sc, "groomer_wys", slider=True)
        u.prop(sc, "groomer_r", slider=True)
        u.separator()
        u.operator("groomer.ruchy", icon="ANIM")
        u.operator("groomer.od_nowa", icon="FILE_REFRESH")


KLASY = (GROOMER_OT_strzyz, GROOMER_OT_ruchy, GROOMER_OT_od_nowa, GROOMER_PT_panel)


def zarejestruj():
    for c in KLASY:
        stara = getattr(bpy.types, c.__name__, None)
        if stara:
            bpy.utils.unregister_class(stara)
        bpy.utils.register_class(c)
    F = bpy.props.FloatProperty
    bpy.types.Scene.groomer_wys = F(name="Długość po cięciu", default=WYSOKOSC_CIECIA, min=.002, max=.04, unit="LENGTH", precision=3, update=zmien_nastawy)
    bpy.types.Scene.groomer_r = F(name="Promień cięcia", default=PROMIEN_CIECIA, min=.01, max=.12, unit="LENGTH", precision=3, update=zmien_nastawy)


# ---------------------------------------------------------- scena i kamery ---
def skieruj(o, cel):
    o.rotation_euler = (Vector(cel) - o.location).to_track_quat("-Z", "Y").to_euler()


def studio(sc):
    w = bpy.data.worlds.new("Studio")
    if w.node_tree is None:
        w.use_nodes = True
    tlo = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    tlo.inputs[0].default_value, tlo.inputs[1].default_value = (.33, .335, .35, 1), .35
    # kamera widzi ciemne tło, a światło otoczenia zostaje
    wez, lacza = w.node_tree.nodes, w.node_tree.links
    ciemne, mix, promien = wez.new("ShaderNodeBackground"), wez.new("ShaderNodeMixShader"), wez.new("ShaderNodeLightPath")
    ciemne.inputs[0].default_value = (.0085, .0087, .0092, 1)
    lacza.new(promien.outputs["Is Camera Ray"], mix.inputs[0])
    lacza.new(tlo.outputs[0], mix.inputs[1])
    lacza.new(ciemne.outputs[0], mix.inputs[2])
    lacza.new(mix.outputs[0], next(n for n in wez if n.type == "OUTPUT_WORLD").inputs["Surface"])
    sc.world = w
    z0 = -WYS_STOLU
    podl = siatka(sc, "Podloga", np.array([(-500, -500, z0), (500, -500, z0), (500, 500, z0), (-500, 500, z0)], float), np.array([(0, 1, 2, 3)]),
                  material("Podloga", (.045, .046, .049), .6))
    kolizja(podl, .75, .6)
    guma = material("Stol_Mata", (.028, .029, .031), .62)
    stal = material("Stol_Stal", (.55, .56, .58), .30)
    wezly(stal).nodes["Principled BSDF"].inputs["Metallic"].default_value = 1
    blat = bryla(sc, "Stol", guma, [(-.55, -.34, -.030, .50, .34, 0)], .010)
    kolizja(blat, .65, .5)
    bryla(sc, "Stol_Rama", stal, [(-.555, -.345, -.036, .505, .345, -.029)]
          + [(x, y, z0, x + .035, y + .035, -.034) for x in (-.50, .415) for y in (-.30, .265)]
          + [(-.50, y, z0 + .16, .45, y + .02, z0 + .18) for y in (-.292, .273)], .004)
    for n, poz, moc, rozm, kol in (("Glowne", (2.0, 1.5, 2.3), 95, 1.3, (1, .96, .90)),
                                   ("Wypelnienie", (.2, 3.2, .8), 30, 2.4, (.90, .95, 1)),
                                   ("Kontra", (-2.2, .4, 2.2), 95, 1.1, (1, .96, .91))):
        l = bpy.data.lights.new(n, "AREA")
        l.energy, l.size, l.color = moc, rozm, kol
        o = bpy.data.objects.new(n, l)
        o.location = poz
        skieruj(o, (0, 0, .30))
        sc.collection.objects.link(o)
    for n, (poz, cel, ogn) in UJECIA.items():
        k = bpy.data.cameras.new("Kamera_" + n)
        k.lens, k.clip_start = ogn, .05
        o = bpy.data.objects.new("Kamera_" + n, k)
        o.location = poz
        skieruj(o, cel)
        sc.collection.objects.link(o)
    sc.camera = sc.objects["Kamera_calosc"]


UJECIA = {   # nazwa: (pozycja kamery, cel, ogniskowa)
    "calosc": ((1.22, 2.30, .84), (-.10, .02, .25), 50),
    "blisko": ((.62, 1.62, .72), (-.09, .04, .37), 46),
    "stol": ((.75, 1.35, .42), (-.03, .22, .03), 45),
}


def ustaw_render(sc):
    sc.render.engine = "CYCLES"
    sc.render.resolution_x, sc.render.resolution_y = ROZDZIELCZOSC
    sc.render.resolution_percentage = 100
    c = sc.cycles
    c.samples, c.use_adaptive_sampling, c.adaptive_threshold, c.use_denoising = PROBKI, True, .02, True
    c.max_bounces, c.glossy_bounces, c.transmission_bounces, c.diffuse_bounces = 14, 8, 14, 3
    c.sample_clamp_indirect = 4
    sc.cycles_curves.shape, sc.cycles_curves.subdivisions = "RIBBONS", 2
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Medium High Contrast"
    sc.view_settings.exposure = .70
    try:                                                     # karta graficzna, jeśli jest
        pr = bpy.context.preferences.addons["cycles"].preferences
        for typ in ("OPTIX", "CUDA", "HIP", "METAL", "ONEAPI"):
            try:
                pr.compute_device_type = typ
            except TypeError:
                continue
            pr.get_devices()
            if any(d.type == typ for d in pr.devices):
                for d in pr.devices:
                    d.use = d.type == typ
                c.device = "GPU"
                break
    except Exception as e:
        print("Render na procesorze:", e)


def renderuj(sc, klatki, ujecia):
    """Przewija od początku (symulacja musi znać poprzednie klatki) i renderuje wybrane."""
    os.makedirs(FOLDER_RENDER, exist_ok=True)
    for f in range(sc.frame_start, max(klatki) + 1):
        sc.frame_set(f)
        for n in ujecia if f in klatki else ():
            sc.camera = sc.objects["Kamera_" + n]
            sc.render.filepath = FOLDER_RENDER + "%s_%04d.png" % (n, f)
            bpy.ops.render.render(write_still=True, scene=sc.name)
            print("RENDER", sc.render.filepath)


def pokaz_w_oknie():
    """Widok 3D: kolory materiałów, kamera i otwarta zakładka Groomer."""
    for a in okno().screen.areas if okno() else ():
        if a.type == "VIEW_3D":
            s = a.spaces.active
            s.show_region_ui, s.shading.color_type = True, "MATERIAL"
            s.region_3d.view_perspective = "CAMERA"
            for r in a.regions:
                if r.type == "UI":
                    try:
                        r.active_panel_category = "Groomer"
                    except (AttributeError, TypeError):                     # panel jeszcze się nie narysował
                        pass


# -------------------------------------------------------------------- całość ---
def wlasny_pies(sc):
    """Twoja siatka: równa sierść na całym ciele, czesana do tyłu i w dół."""
    zr = bpy.data.objects[OBIEKT_PSA]
    me = bpy.data.meshes.new_from_object(zr.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    me.transform(zr.matrix_world)
    me.name = "Pies_Baza"
    me.calc_loop_triangles()
    P = np.array([v.co for v in me.vertices])
    N = np.array([v.normal for v in me.vertices])
    F = np.array([t.vertices for t in me.loop_triangles])
    mat = me.materials[0] if me.materials else material("Skora", (.45, .27, .15), .75)
    bpy.data.meshes.remove(me)
    baza = siatka(sc, "Pies_Baza", P, F, mat)
    maski = {}
    for n in ("futro_dlugosc", "futro_gestosc", "futro_fala", "futro_ciemne"):
        g = zr.vertex_groups.get(n)
        maski[n] = np.full(len(P), {"futro_dlugosc": .62, "futro_gestosc": 1., "futro_fala": .9, "futro_ciemne": .4}[n])
        if g and len(zr.data.vertices) == len(P):
            maski[n] = np.array([next((e.weight for e in v.groups if e.group == g.index), 0.) for v in zr.data.vertices])
    return baza, P, F, N, maski, None, None


def pies_z_pliku(sc):
    opis, bin_ = wczytaj_baze()
    m = {"skora": material("Skora", (.45, .27, .15), .75, atrybut="kolor_skory"),
         "oko": material("Oko", (.012, .006, .004), .12, powloka=1.0),
         "nos": material("Nos", (.006, .005, .005), .46, powloka=.12),
         "jezyk": material("Jezyk", (.55, .17, .18), .35, sss=.5, powloka=.2),
         "pazur": material("Pazur", (.05, .035, .025), .4)}
    m["nos_k"], m["powieka"] = m["nos"], material("Powieka", (.030, .016, .010), .5)
    baza, dzieci = None, []
    for d in opis["siatki"]:
        if d["m"] not in m:                                                  # pomocnicza obwiednia z gry
            continue
        P, F = bin_(d["p"], 3).astype(float), bin_(d["i"], 3).astype(int)
        q, nr = P[F], bin_(d["nr"], 3)[F[:, 0]]
        if (np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]) * nr).sum() < 0:
            F = F[:, ::-1]
        o = siatka(sc, "Pies_Baza" if d["n"] == "cialo" else "Pies_" + d["n"].capitalize(), P, F, m[d["m"]])
        if d["n"] == "cialo":
            baza, dc, Pb, Fb, Nb = o, d, P, F, jednostkowe(bin_(d["nr"], 3).astype(float))
        else:
            dzieci.append(o)
    for o in dzieci:
        o.parent = baza
    kol = np.ones((len(Pb), 4), np.float32)
    kol[:, :3] = (bin_(dc["k"], 3) / 255.0) ** 2.2 * np.array([.55, .38, .24])
    baza.data.color_attributes.new("kolor_skory", "FLOAT_COLOR", "POINT").data.foreach_set("color", kol.ravel())
    return baza, Pb, Fb, Nb, policz_maski(Pb, Nb, opis, bin_, dc), opis, bin_


def main(klatki, ujecia, zapisz=True):
    sc = nowa_scena()
    sc.gravity = (0, 0, -GRAWITACJA_SCENY)
    sc.render.fps, sc.frame_start = 24, 1
    baza, Pb, Fb, Nb, maski, opis, bin_ = wlasny_pies(sc) if OBIEKT_PSA else pies_z_pliku(sc)

    # UV: każdy trójkąt ma własne pole, więc przypięcie włosa jest jednoznaczne
    s, i = math.ceil(math.sqrt(len(Fb))), np.arange(len(Fb))
    uvs = (np.stack([i % s, i // s], 1)[:, None] + np.array([[.1, .1], [.9, .1], [.1, .9]])[None]) / s
    baza.data.uv_layers.new(name=UV).data.foreach_set("uv", uvs.astype(np.float32).ravel())
    for n, w in maski.items():
        vg = baza.vertex_groups.new(name=n)
        for w_ in np.unique(np.round(w, 2)):
            vg.add(np.nonzero(np.round(w, 2) == w_)[0].tolist(), float(w_), "REPLACE")

    # futro
    R, Nr, sciana, bar, dl, fala, pole = posadz_przewodniki(Pb, Nb, Fb, maski)
    if opis:
        G, U = kierunek_futra(R, Nr, opis, bin_)
        wir = np.mean([e[:3] for e in opis["oczy"]], 0) + np.array([.012, 0, .035])
    else:
        G = np.array([-1., 0, -.6]) - Nr * (Nr @ np.array([-1., 0, -.6]))[:, None]
        G, U, wir = jednostkowe(G), np.full(len(R), .4), np.array([0., 0, 1e3])
    drzewo = BVHTree.FromPolygons(Pb.tolist(), Fb.tolist())
    C = uloz_przewodniki(R, Nr, dl, fala, G, U, wir, drzewo)
    mat = material_wlosa()
    futro = krzywe("Futro_Zrodlo", C, mat)                                     # przed strzyżeniem; samo się nie renderuje
    sc.collection.objects.link(futro)
    futro.parent = baza
    # futro rośnie na nieruchomej kopii skóry, więc nie przelicza się w każdej klatce
    skora = bpy.data.objects.new("Pies_Skora", baza.data)
    sc.collection.objects.link(skora)
    skora.parent, skora.hide_render = baza, True
    skora.hide_set(True)
    futro.data.surface, futro.data.surface_uv_map = skora, UV
    ustaw_atrybut(futro.data, "surface_uv_coordinate", "FLOAT2", "CURVE", (uvs[sciana] * bar[..., None]).sum(1))
    print("PRZEWODNIKI", len(R), "| WŁOSY W RENDERZE ok.", len(R) * DZIECI_RENDER)

    # maszynka, maska i strzyżenie
    kula = zbuduj_maszynke(sc)
    kula.location = (.5, .6, .6)
    modyfikator(baza, "Maska strzyżenia", grupa_maski(), Maszynka=kula)
    dodaj_modyfikatory(futro, skora, len(R), pole)
    widoczne = bpy.data.objects.new("Futro", bpy.data.hair_curves.new("Futro"))
    sc.collection.objects.link(widoczne)
    widoczne.parent = baza
    widoczne.data.materials.append(mat)
    modyfikator(widoczne, "Strzyżenie", grupa_strzyzenia(), Futro=futro, Pies=baza)
    futro.hide_render = True
    futro.hide_set(True)

    # kolizje i emiter pod ostrzem
    studio(sc)
    zas = siatka(sc, "Pies_Kolizja", Pb + Nb * .010, Fb, baza.data.materials[0])   # kępki zsuwają się po psie
    zas.modifiers.new("Uproszczenie", "DECIMATE").ratio = min(1.0, 2500 / len(Fb))
    bpy.context.view_layer.update()
    prosta = bpy.data.meshes.new_from_object(zas.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    zas.modifiers.clear()
    zas.data = prosta
    kolizja(zas, .12, 0, .6)
    zas.hide_render, zas.display_type = True, "WIRE"
    zas.hide_set(True)
    kepki_wlosow(sc, mat)
    em = siatka(sc, "Emiter_Sierci", np.array([(-.012, -.020, .016), (.016, -.020, .012), (.016, .020, .012), (-.012, .020, .016)]),
                np.array([(0, 1, 2, 3)]), mat)
    em.parent = kula
    em.show_instancer_for_render = em.show_instancer_for_viewport = False

    sc["groomer_promien"], sc["groomer_koniec"] = PROMIEN_CIECIA, 1
    ustaw_render(sc)
    bpy.context.view_layer.update()
    gotowe_ruchy(sc)
    sc.frame_set(1)
    if klatki:
        renderuj(sc, klatki, ujecia)
        sc.frame_set(1)
    if not bpy.app.background:
        pokaz_w_oknie()
    if zapisz:
        os.makedirs(os.path.dirname(PLIK_BLEND), exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=PLIK_BLEND, copy=not bpy.app.background)
        print("ZAPISANO", PLIK_BLEND)


zarejestruj()
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
with bpy.context.temp_override(window=okno()):
    main([int(a) for a in arg if a.isdigit()], [a for a in arg if a in UJECIA] or ["calosc"], "bez_zapisu" not in arg)
