"""Tramola: B ölü açıdayken zikzakla gidiş, ölü açıdan çıkış ve yolda rüzgar dönmesi.

Hareketin kendisi Python'da (simulate_tack) hesaplanır; geniş taramalar aynı sonucu veren JS sürümüyle yapılır
(eşitlik test_js_tack_identical ile sınanır), çünkü çok daha hızlıdır.
"""
import json
import math
import os
import sys
from dataclasses import asdict, replace

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import app  # noqa: E402

P0, SAILS = app.Params(), ("wing", "soft")
# Tramola mantığı, payı olan bir tekneyle sınanır: motor suda değil, direk 0.25 m. Varsayılan 0.236 m sınırda: motorsuz tekne B'ye
# tramolayla varıyor ama ölü açıda duran tekne çıkamayabiliyor. Varsayılan direk: test_default_mast_* (detay/yelken/v2_kontrol.md).
P = replace(P0, x_mast=0.25, CDA_motor=0.0)
AP = app.Autopilot(rud_max=app.RUD_MAX_BOAT)


@pytest.fixture(scope="module")
def js():
    mr = pytest.importorskip("py_mini_racer")
    ctx = mr.MiniRacer()
    with open(os.path.join(os.path.dirname(app.__file__), "sim_physics.js"), encoding="utf-8") as fh:
        ctx.eval(fh.read())
    return ctx


def setup(sail, B, h0, tws=10, trim="opt", man=0, p=P, **tk):
    tk = app.Tacker(**{"twa_up": 55.0, "motor": 0.0, **tk})      # mantık testleri motorsuz teknenin açısıyla; motor yardımı ayrı sınanır
    rt = app.tack_start((0, 0), B, h0, tws, trim, man, sail, p, tk)
    if "t_max" not in {k for k, v in asdict(tk).items() if v != getattr(app.Tacker(), k)}:
        tk = replace(tk, t_max=app.tack_time_limit(rt["L"], rt["V_up"]))
    return rt, tk


def jsrun(js, sail, B, h0, tws=10, trim="opt", man=0, p=P, ap=AP, **tk):
    rt, tk = setup(sail, B, h0, tws, trim, man, p, **tk)
    args = (rt, asdict(tk), asdict(ap), app.sim_env(tws, trim, man, sail, p))
    out = json.loads(js.eval("JSON.stringify(SIM.simulateTack(%s))" % ",".join(json.dumps(a) for a in args)))
    out["rec"] = {k: np.asarray(v, float) for k, v in out["rec"].items()}
    out["lim"] = rt["lim"]
    return out


@pytest.mark.parametrize("sail,B,h0,tws,shift,trim,man", [
    ("wing", (0, 40), 0, 10, 0, "opt", 0), ("soft", (0, 40), 0, 10, 0, "opt", 0),
    ("soft", (60, 30), 63, 10, 50, "opt", 0), ("wing", (-40, 30), 200, 15, -40, "opt", 0),
    ("soft", (10, 40), 90, 15, 0, False, 18), ("wing", (0, 40), 60, 10, 20, True, 0)])
def test_js_tack_identical(js, sail, B, h0, tws, shift, trim, man):
    """Tarayıcıdaki tramola benzetimi Python'dakiyle aynı: kipler, dümen, ıskota, yol ve kuvvetler."""
    kw = dict(half_width=10.0, shift=float(shift), t_shift=20.0, t_max=110.0)
    rt, tk = setup(sail, B, h0, tws, trim, man, **kw)
    r = app.simulate_tack(rt, tk, AP, tws, trim, man, sail, P)
    q = jsrun(js, sail, B, h0, tws, trim, man, **kw)
    assert (q["status"], q["n_tack"], q["n_irons"]) == (r["status"], r["n_tack"], r["n_irons"])
    for k in app.TACK_KEYS:
        assert np.allclose(q["rec"][k], np.asarray(r[k], float), atol=1e-7), k


@pytest.mark.parametrize("sail", SAILS)
def test_tack_physics_is_unchanged(sail):
    """Tramola benzetimi aynı fiziği kullanır: rüzgar dönmemişken türevler rota benzetimiyle aynı; rüzgar wd kadar
    dönünce sonuç, bütün sahnenin wd kadar dönmüş halidir."""
    st = np.array([3.0, -2.0, 70.0, 0.8, 0.05, 0.1])
    a, _ = app._tack_deriv(st, 0.2, 30.0, 0.0, 10, sail, P)
    b, _ = app._route_deriv(st, 0.2, 10, False, 30.0, sail, P)
    assert np.allclose(a, b, atol=1e-12)
    c, _ = app._tack_deriv(st + np.array([0, 0, 40.0, 0, 0, 0]), 0.2, 30.0, 40.0, 10, sail, P)
    assert np.allclose(c[2:], a[2:], atol=1e-12) and math.isclose(np.hypot(*c[:2]), np.hypot(*a[:2]), rel_tol=1e-12)


@pytest.mark.parametrize("sail,tws", [("wing", t) for t in (3, 5, 10, 18, 25)] + [("soft", t) for t in (3, 5, 10, 13.6, 15)])
def test_reaches_upwind_mark_by_tacking(js, sail, tws):
    """B tam rüzgar üstünde: düz rota imkansız; tekne tramolalarla varır ve koridordan fazla taşmaz.
    Bez yelken 15 kt'a kadar: v2'nin çalışma sınırı 7 m/s (13.6 kt); 16-18 kt'ta tramola güvenilir değil (v2_kontrol.md)."""
    r = jsrun(js, sail, (0, 150), 60, tws)
    assert r["status"] == "reached" and r["n_tack"] >= 3
    assert np.abs(r["rec"]["e"]).max() < app.Tacker().half_width + 12.0
    assert app.simulate_route((0, 0), (0, 150), 0, 60, tws, "opt", 0, sail, P, AP, t_max=1)["track_nogo"]


@pytest.mark.parametrize("sail", SAILS)
@pytest.mark.parametrize("h0", [0, 25, -30])
def test_escapes_irons_and_continues(js, sail, h0):
    """Ölü açıda DURAN tekne geri kayarak çıkar, sonra B'ye varır."""
    r = jsrun(js, sail, (60, 110), h0)
    assert r["events"][0][1] == 3 and r["rec"]["V"][0] == 0.0
    assert r["rec"]["u"].min() < -0.05                               # geri geri kayma
    assert r["status"] == "reached"


@pytest.mark.parametrize("sail", SAILS)
@pytest.mark.parametrize("shift", [50.0, 110.0])
def test_wind_shift_puts_route_in_nogo(js, sail, shift):
    """Doğrudan giderken rüzgar döner ve rota ölü açıya girer: Rota kipi biter, tramolayla B'ye varılır."""
    B = (200, 60) if shift < 90 else (200, -60)
    r = jsrun(js, sail, B, app.tack_start((0, 0), B, 0, 10, "opt", 0, sail, P, app.Tacker())["chi"], shift=shift, t_shift=40.0)
    m, t = r["rec"]["mode"], r["rec"]["t"]
    assert np.all(m[t < 40.0] == 0) and m[np.searchsorted(t, 42.0)] != 0
    assert r["status"] == "reached" and r["n_tack"] >= 1


@pytest.mark.parametrize("sail", SAILS)
def test_no_tack_when_course_is_free(js, sail):
    """Rota ölü açıda değilse tramola atılmaz."""
    for B in ((150, 0), (100, -100), (-120, 40)):
        chi = math.degrees(math.atan2(*B))
        r = jsrun(js, sail, B, chi)
        assert r["status"] == "reached" and r["n_tack"] == 0 and r["n_irons"] == 0


@pytest.mark.parametrize("sail", SAILS)
def test_limits_respected(js, sail):
    """Dümen ±29°, servo ve ıskota vinci hız sınırları aşılmaz; ıskota 0–90° arasında kalır."""
    r = jsrun(js, sail, (0, 100), 0, sheet_rate=15.0)["rec"]
    assert np.abs(r["dr"]).max() <= app.RUD_MAX_BOAT + 1e-9
    assert np.abs(np.diff(r["sheet"])).max() <= 15.0 * 0.25 + 1e-6
    assert r["sheet"].min() >= 0 and r["sheet"].max() <= 90.0


def test_stall_free_rudder_stays_below_limit():
    """Dümenin yerel akışa göre hücum açısı sınırı aşmaz; geri giderken komut işareti ters döner."""
    rng = np.random.default_rng(0)
    for _ in range(300):
        u, v, r, w = rng.uniform(-1.5, 3), rng.uniform(-.2, .2), rng.uniform(-.1, .1), rng.uniform(-90, 90)
        d = app.stall_free_rudder(w, u, v, r, P, 21.0, 90.0)
        a = math.degrees(math.atan2(v + r * P.x_rud, u))
        a = a if abs(a) <= 90 else float(app.wrap180(a + 180))
        assert abs(d + a) <= 21.0 + 1e-9
    assert app.stall_free_rudder(90, 1.0, 0, 0, P, 21, 29) > 0 > app.stall_free_rudder(90, -1.0, 0, 0, P, 21, 29)


def test_soft_sail_needs_eased_sheet(js):
    """Bez yelkende tramola yalnız dümenle olmaz: ıskota çok yavaş boşlanırsa (3°/s, 10 kt) tekne B'ye varamaz."""
    assert jsrun(js, "soft", (0, 100), 0, sheet_rate=15.0)["status"] == "reached"
    assert jsrun(js, "soft", (0, 100), 0, sheet_rate=3.0)["status"] == "time"


@pytest.mark.parametrize("sail", SAILS)
@pytest.mark.parametrize("seed", [1, 2])
def test_random_scenarios_all_arrive(js, sail, seed):
    """Rastgele B, pruva, rüzgar hızı ve rüzgar dönmesi: hepsinde B'ye varılır."""
    rng = np.random.default_rng(seed)
    for _ in range(12):
        br, d = rng.uniform(0, 2 * math.pi), rng.uniform(40, 200)
        kw = dict(tws=int(rng.integers(3, 26)), shift=float(rng.uniform(-90, 90)), t_shift=float(rng.uniform(0, 90)),
                  half_width=float(rng.uniform(10, 40)))
        B, h0 = (d * math.sin(br), d * math.cos(br)), float(rng.uniform(0, 360))
        r = jsrun(js, sail, B, h0, **kw)
        assert r["status"] == "reached", (sail, B, h0, kw)


@pytest.mark.xfail(strict=True, reason="Motor YARDIMI OLMADAN, pervane kilitliyken 0.236 m'deki direkle tekne tramoladan sonra ölü açıda kalıyor.")
@pytest.mark.parametrize("tws", [6, 10, 13.6])
def test_default_mast_tacks_with_locked_propeller(js, tws):
    """Bilinen sorun; motor yardımının gerekçesi. Yardımla geçiyor: test_motor_assist_*."""
    assert jsrun(js, "soft", (0, 150), 60, tws, p=P0, twa_up=60.0)["status"] == "reached"


@pytest.mark.parametrize("tws", [10, 13.6])
def test_default_mast_tacks_with_freewheeling_propeller(js, tws):
    """Pervane serbest dönerse (CD·A 0.009) aynı direkle, 60° orsa açısıyla tramola oluyor."""
    assert jsrun(js, "soft", (0, 150), 60, tws, p=replace(P0, CDA_motor=0.009), twa_up=60.0)["status"] == "reached"


@pytest.mark.parametrize("tws", [6, 10, 13.6])
def test_default_mast_tacks_without_motor(js, tws):
    """Motor sudan çıkarılınca varsayılan direkle (0.236 m) tramola oluyor."""
    assert jsrun(js, "soft", (0, 150), 60, tws, p=replace(P0, CDA_motor=0.0))["status"] == "reached"


ASSIST = {k: getattr(app.Tacker(), k) for k in ("twa_up", "motor")}      # uygulamanın varsayılanı: 70°, 10 N


@pytest.mark.parametrize("sail", SAILS)
@pytest.mark.parametrize("cda", [0.009, 0.020])
@pytest.mark.parametrize("tws", [4, 6, 10, 13.6])
def test_motor_assist_reaches_upwind_mark(js, sail, cda, tws):
    """Varsayılan tekne, tramolada 10 N motor yardımıyla B'ye varır; motor kısa çalışır, bacaklarda kapalıdır."""
    r = jsrun(js, sail, (0, 150), 70, tws, p=replace(P0, CDA_motor=cda), **ASSIST)
    mot, mode = r["rec"]["mot"], r["rec"]["mode"]
    assert r["status"] == "reached" and r["n_tack"] >= 3
    assert set(np.unique(mot)) == {0.0, ASSIST["motor"]} and np.isin(mode[mot > 0], app.MOTOR_MODES).all()
    starts = np.flatnonzero((mot[1:] > 0) & (mot[:-1] == 0)).size
    assert (mot > 0).sum() * 0.25 / starts <= app.Tacker().motor_t + 0.5
    assert (mot > 0).mean() < 0.25


@pytest.mark.parametrize("h0", [0, 25, -30])
def test_motor_assist_escapes_irons(js, h0):
    """Kilitli pervaneyle ölü açıda duran tekne motor yardımıyla çıkıp B'ye varır (yardımsız çıkamıyor)."""
    assert jsrun(js, "soft", (60, 110), h0, p=P0, **ASSIST)["status"] == "reached"
    assert jsrun(js, "soft", (60, 110), h0, p=P0, **{**ASSIST, "motor": 0.0}, t_max=900.0)["status"] == "time"


def test_motor_thrust_is_pure_surge():
    """Motor itişi yalnız ileri ivmeyi T/(m + m11) kadar artırır; 0 N'da hiçbir şey değişmez."""
    s = np.array([0.0, 0.0, 70.0, 0.8, 0.05, 0.1])
    a, b = (app._tack_deriv(s, 0.2, 30.0, 0.0, 10, "soft", P0, T)[0] for T in (0.0, 10.0))
    assert np.allclose(b - a, [0, 0, 0, 10.0 / (P0.mass + P0.m11), 0, 0], atol=1e-12)


def test_js_tack_identical_with_motor(js):
    """Motor direnci ve motor yardımı Python'da ve tarayıcıda aynı."""
    kw = dict(half_width=10.0, t_max=60.0, **ASSIST)
    rt, tk = setup("soft", (0, 40), 70, p=P0, **kw)
    r, q = app.simulate_tack(rt, tk, AP, 10, "opt", 0, "soft", P0), jsrun(js, "soft", (0, 40), 70, p=P0, **kw)
    assert max(r["mot"]) == ASSIST["motor"]
    for k in app.TACK_KEYS:
        assert np.allclose(q["rec"][k], np.asarray(r[k], float), atol=1e-7), k


def test_irons_exit_does_not_hang_near_beam(js):
    """Ölü açıdan çıkarken tekne 90°'ye varmadan (≈89°) dengeye oturabiliyor; orada beklemeden hızlanmaya geçer."""
    r = jsrun(js, "wing", (-66.1218, 84.9302), 330.8719, 17, shift=16.1104, t_shift=2.2042, half_width=30.2038)
    assert r["status"] == "reached"


def test_trim_without_drive_is_flagged():
    """Orsada itiş vermeyen trim seçilirse bildirilir, hesap çökmez."""
    rt, _ = setup("wing", (0, 50), 0, trim=False, man=90)
    assert not rt["can_up"] and rt["V_up"] > 0


def test_ui_tack_page():
    """Tramola sayfası açılır, örnek senaryolar değerleri değiştirir; orsa açısı ölü açıya girerse uyarı verir."""
    from streamlit.testing.v1 import AppTest
    at = AppTest.from_file(os.path.join(os.path.dirname(app.__file__), "app.py"), default_timeout=300).run()
    at._page_hash = next(h for h, i in at._registered_pages.items() if i.get("url_pathname") == app.TACK_URL)
    at.run()
    page = " ".join(m.value for m in at.main.markdown)
    assert not at.exception and "Tramola" in page and "Orsa hızı" in page
    at.button(key="tk_p2").click().run()
    assert not at.exception and at.number_input(key="tk_h0__w").value == 0.0 and at.number_input(key="tk_by__w").value == 170.0
    assert not at.warning
    next(b for b in at.button if b.label == "Bez Yelken").click().run()       # varsayılan tekne: bez yelkenle de uyarı yok
    assert not at.exception and not at.warning and at.number_input(key="tk_mt__w").value == app.Tacker().motor
    at.number_input(key="tk_up__w").set_value(40.0).run()
    assert not at.exception and "ölü açı sınırına" in at.warning[0].value


def test_default_route_is_due_north():
    """Açılış senaryosu: A güneyde, B tam kuzeyde (rüzgar kuzeyden, rota dikey ve tam ölü açıda)."""
    _, B, _, shift, _ = app.TACK_PRESETS[0]
    assert B[0] == 0.0 and B[1] > 0 and shift == 0.0


@pytest.mark.parametrize("A,B", [((0, 0), (0, 200)), ((-40, 25), (130, -60)), ((10, 300), (10, 20)), ((0, 0), (-5000, 4000))])
def test_dragged_route_matches_python(js, A, B):
    """Haritada A/B taşınınca tarayıcının kurduğu rota, Python'un aynı noktalarla kurduğuyla aynı."""
    tk = app.Tacker()
    r0 = app.tack_start((0, 0), (0, 150), 60, 10, "opt", 0, "soft", P, tk)
    r1 = app.tack_start(A, B, 60, 10, "opt", 0, "soft", P, tk)
    rt, t = json.loads(js.eval("JSON.stringify(SIM.tackRoute(%s))" % ",".join(json.dumps(q) for q in (r0, asdict(tk), A, B))))
    assert set(rt) == set(r1)
    for k in r1:
        assert np.allclose(rt[k], r1[k], atol=1e-9), k
    assert math.isclose(t["t_max"], app.tack_time_limit(r1["L"], r1["V_up"]), rel_tol=1e-12)


def test_drag_updates_number_boxes(monkeypatch):
    """Haritadan gelen A/B sayı kutularının değerlerine yazılır, sınır dışı değer kırpılır."""
    ss = {"tk_map": {"A": [3, -4], "B": [50, 9000], "seq": 7}, "tk_h0": 60.0}
    monkeypatch.setattr(app.st, "session_state", ss)
    app._tack_dragged()
    assert (ss["tk_ax"], ss["tk_ay"], ss["tk_bx"], ss["tk_by"], ss["tk_seq"], ss["tk_h0"]) == (3.0, -4.0, 50.0, 5000.0, 7, 60.0)


def test_tack_html_is_complete():
    h = app._tack_html()
    assert "/*__SIM__*/" not in h and "__DATA__" not in h and "simulateTack" in h and "streamlit:componentReady" in h
    rt, tk = setup("soft", (0, 100), 0)
    json.dumps(app._tack_data(rt, app.sim_env(10, "opt", 0, "soft", P), tk, AP, 10, "soft", P), allow_nan=False)
    assert {k for k, _ in app.TACK_CSV} - {"Vkt"} == set(app.TACK_KEYS)
