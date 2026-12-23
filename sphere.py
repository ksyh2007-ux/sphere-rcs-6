from math import pi
from scipy.special import spherical_jn, spherical_yn


class Sphere:
    def calculate(self, d, f):
        r = d / 2
        wavelength = 299792458 / f
        x = 2 * pi * r / wavelength
        total = 0

        j0 = spherical_jn(0, x)
        h0 = j0 + 1j * spherical_yn(0, x)

        for n in range(1, 31):
            j = spherical_jn(n, x)
            h = j + 1j * spherical_yn(n, x)
            a = j / h
            b = (x * j0 - n * j) / (x * h0 - n * h)
            total += (-1)**n * (n + 0.5) * (b - a)

            j0 = j
            h0 = h

        rcs = wavelength**2 / pi * abs(total)**2
        return wavelength, rcs
