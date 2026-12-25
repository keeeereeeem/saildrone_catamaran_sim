"""Iskota geometrisi ve servo bağıntısı testleri (detay/elektronik/iskota.py)."""
import math
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "detay", "elektronik"))
import iskota  # noqa: E402

G = iskota.Iskota()


@pytest.mark.parametrize("delta", (5, 10, 30, 45, 60, 85))
def test_pwm_boom_round_trip(delta):
    assert G.boom_from_pwm(G.pwm_from_boom(delta)) == pytest.approx(delta, abs=1e-6)


def test_pwm_is_monotonic_and_bounded():
    p = [G.pwm_from_boom(x) for x in range(5, 86)]
    assert all(b > a for a, b in zip(p, p[1:]))
    assert p[0] == pytest.approx(G.pwm_min) and p[-1] == pytest.approx(G.pwm_max)
    assert G.pwm_from_boom(0) == G.pwm_min and G.pwm_from_boom(120) == G.pwm_max
    assert G.pwm_from_boom(-40) == G.pwm_from_boom(40)          # iki kontra simetrik


@pytest.mark.parametrize("delta", (10, 30, 60, 85))
def test_arm_is_derivative_of_length(delta):
    """Sanal iş: moment kolu = dl/d(delta)."""
    e = 1e-4
    num = (G.length(delta + e) - G.length(delta - e)) / math.radians(2 * e)
    assert G.arm(delta) == pytest.approx(num, rel=1e-6)


def test_hand_check():
    """El hesabı: 0.50 m2, 25 kt: q = 0.6125*12.861^2 = 101.3 Pa, C_N = 1.392 -> F_N = 70.5 N."""
    assert iskota.sail_normal_force(0.50, 25) == pytest.approx(70.5, abs=0.2)


def test_drum_covers_full_travel():
    assert 2 * math.pi * G.drum_radius * G.turns == pytest.approx(G.travel)


def test_v2_layout_matches_document():
    """v2 belgesi: 58 cm ip (direk 4 cm öne alınınca 60 cm), Ø32 mm tambur, 10 turluk vinç, en çok 36.5 kg.cm."""
    assert G.travel == pytest.approx(0.60, abs=0.01)
    assert iskota.Iskota(a=0.51).travel == pytest.approx(0.58, abs=0.01)
    assert G.drum_radius == pytest.approx(0.016, abs=0.0005) and G.turns < 10
    assert max(G.torque_kgcm(87.0, x) for x in range(5, 86)) < 36.5 / 2


@pytest.mark.parametrize("da, expected", [
    (0.33, {5: 193, 10: 108, 30: 64, 90: 77}),      # A düzeni
    (0.50, {5: 88, 10: 54, 30: 39, 90: 50}),        # B düzeni
])
def test_tension_matches_mechanical_table(da, expected):
    """Kişi 2'nin ortak plandaki gerilme tablosu (25 kt, 72 N yelken kuvveti) bağımsız hesapla ±%5 tutmalı."""
    g = iskota.Iskota(d=da, a=da, h=0.10, alt_kenar=0.70, delta_max=90.0)      # tablo 100 mm yükseklik farkı içindi; yeni düzende 85 mm
    for delta, t in expected.items():
        assert g.tension(72.0, delta) == pytest.approx(t, rel=0.05)