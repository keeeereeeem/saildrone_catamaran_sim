"""
Iskota (yelken ipi) hesabı: ip kuvveti, sarılacak ip boyu, vinç torku ve servo <-> bumba açısı bağıntısı.

Geometri (gövde ekseni, direk orijinde): ip bumbaya direkten d kadar uzakta bağlanır, güvertede direğin a kadar
gerisindeki makaradan geçer; bumba ile makara arasında h yükseklik farkı vardır. Bumba açısı delta (0 = ortada).

    ip boyu     l(delta) = sqrt(d^2 + a^2 - 2 d a cos(delta) + h^2)
    moment kolu k(delta) = d a sin(delta) / l(delta)          (= dl/d(delta))
    ip kuvveti  T = M_bumba / k,   M_bumba = F_N * ce_frac * alt_kenar

Iskota yalnız ÇEKER: bağıntı bumbanın en fazla ne kadar açılabileceğini verir; açıya rüzgar getirir.
"""
import math
from dataclasses import dataclass

RHO_AIR = 1.225
KT2MS = 0.514444
KGCM = 0.0980665            # 1 kg.cm = 0.0980665 N.m


@dataclass(frozen=True)
class Iskota:
    d: float = 0.49         # m, ipin bumbadaki yeri (direkten); v2 belgesinde yazmıyor, 58 cm ip boyundan geri hesaplandı
    a: float = 0.554        # m, tepe makarasının direğe uzaklığı (makara v2 belgesindeki Z -300'de; direk Z -854'te)
    h: float = 0.085        # m, makara askısı (Y 295) ile bumba ekseni (Y 380) arası - v2 belgesi
    delta_min: float = 5.0  # derece, en sıkı trim
    delta_max: float = 85.0 # derece, tam açık (v2 belgesi)
    turns: float = 5.9      # kullanılan tur: Ø32 mm tambur; RMG SmartWinch 380J5 en çok 10 tur
    pwm_min: float = 550.0  # us, ip tam sarılı  - VARSAYIM; servo gelince ölçülüp düzeltilecek
    pwm_max: float = 2350.0 # us, ip tam salınmış
    alt_kenar: float = 0.742 # m, yelken alt kenarı (v2)
    ce_frac: float = 0.35   # basınç merkezinin bumba boyunca konumu (simülasyondaki değer)

    def length(self, delta):
        """Bumba ile makara arasındaki ip boyu (m)."""
        c = math.cos(math.radians(delta))
        return math.sqrt(self.d ** 2 + self.a ** 2 - 2 * self.d * self.a * c + self.h ** 2)

    def arm(self, delta):
        """İp kuvvetinin direk ekseni etrafındaki moment kolu (m)."""
        return self.d * self.a * math.sin(math.radians(delta)) / self.length(delta)

    @property
    def travel(self):
        """Sarılacak toplam ip (m)."""
        return self.length(self.delta_max) - self.length(self.delta_min)

    @property
    def drum_radius(self):
        """Bu turla tam aralığı veren tambur yarıçapı (m, ip merkezine kadar)."""
        return self.travel / (2 * math.pi * self.turns)

    def tension(self, F_N, delta):
        """F_N (N) yelken normal kuvveti için ip kuvveti (N)."""
        return F_N * self.ce_frac * self.alt_kenar / self.arm(delta)

    def torque_kgcm(self, F_N, delta):
        return self.tension(F_N, delta) * self.drum_radius / KGCM

    def pwm_from_boom(self, delta):
        """İstenen en büyük bumba açısı (derece) -> servo darbesi (us)."""
        delta = max(self.delta_min, min(self.delta_max, abs(delta)))
        s = (self.length(delta) - self.length(self.delta_min)) / self.travel
        return self.pwm_min + s * (self.pwm_max - self.pwm_min)

    def boom_from_pwm(self, pwm):
        """Servo darbesi (us) -> bumbanın açılabileceği en büyük açı (derece)."""
        s = (max(self.pwm_min, min(self.pwm_max, pwm)) - self.pwm_min) / (self.pwm_max - self.pwm_min)
        l = self.length(self.delta_min) + s * self.travel
        c = (self.d ** 2 + self.a ** 2 + self.h ** 2 - l ** 2) / (2 * self.d * self.a)
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))


def sail_normal_force(area, aws_kt, CL=1.40, CD=0.25, alpha=22.0):
    """Yelkene dik kuvvet (N). CL/CD: yük hesabı için bilerek yüksek tutuldu; simülasyondaki eğrinin tepesi CL 1.22."""
    q = 0.5 * RHO_AIR * (aws_kt * KT2MS) ** 2
    a = math.radians(alpha)
    return q * area * (CL * math.cos(a) + CD * math.sin(a))


def report():
    """v1 seçim tablosu (0,50 / 0,60 m²)."""
    rows = []
    for area, foot in ((0.50, 0.70), (0.60, 0.75)):
        for d, a in ((0.33, 0.33), (0.50, 0.50)):
            for turns in (4.5, 6.8):
                g = Iskota(d=d, a=a, turns=turns, alt_kenar=foot, delta_max=90.0)
                worst = lambda aws: max(g.tension(sail_normal_force(area, aws), x) for x in (5, 10, 15, 30, 60, 90))
                t = [worst(w) for w in (17.0, 25.0)]      # 15 kt'ta 45 derece seyir (görünür 17 kt); 25 kt hamle
                rows.append((area, d, a, turns, g.travel, 1e3 * g.drum_radius, t[0], t[0] * g.drum_radius / KGCM,
                             t[1], t[1] * g.drum_radius / KGCM))
    return rows


if __name__ == "__main__":
    print("alan  d     a     tur  ip(m)  r(mm)  T15(N)  tork15  T25(N)  tork25   (tork kg.cm)")
    for r in report():
        print("%.2f  %.2f  %.2f  %.1f  %.2f   %4.1f   %5.1f   %5.1f   %5.1f   %5.1f" % r)
    g = Iskota()
    print("\nv2: ip %.2f m, tambur r %.1f mm; 87 N yelken kuvvetinde açı: ip kuvveti (N), tork (kg.cm)" % (g.travel, 1e3 * g.drum_radius))
    for x in (5, 10, 20, 24, 45, 85):
        print("%3d°  %5.1f  %5.1f" % (x, g.tension(87.0, x), g.torque_kgcm(87.0, x)))