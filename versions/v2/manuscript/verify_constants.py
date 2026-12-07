from fractions import Fraction
from math import gcd


exceptional_totients = {3: 2, 5: 4, 7: 6, 9: 6, 15: 8}
for denominator, totient in exceptional_totients.items():
    assert sum(gcd(candidate, denominator) == 1
               for candidate in range(1, denominator + 1)) == totient

mass = {denominator: Fraction(1, denominator) for denominator in exceptional_totients}
remainder = 1 - sum(mass.values())
assert remainder == Fraction(46, 315)
coefficient_2 = mass[3] + 2 * mass[5] + mass[7] + mass[9] + 3 * mass[15] + remainder
coefficient_3 = mass[7] + mass[9]
coefficient_5 = remainder
assert tuple(315 * x for x in (coefficient_2, coefficient_3, coefficient_5)) == (420, 80, 46)
assert 3**7 > 2**11 and 5**7 > 2**16
margin = (coefficient_2 + coefficient_3 * Fraction(11, 7)
          + coefficient_5 * Fraction(16, 7)) / 2 - 1
assert margin == Fraction(73, 2205) > Fraction(1, 32)
print('Totients at 3, 5, 7, 9, 15 and reciprocal remainder 46/315 verified.')
print('Logarithmic coefficients (420, 80, 46)/315 and both power comparisons verified.')
print('The resulting gap coefficient 73/2205 exceeds 1/32.')
