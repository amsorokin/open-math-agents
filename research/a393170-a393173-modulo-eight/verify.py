#!/usr/bin/env python3
"""Check Paul D. Hanna's sequences A393170 and A393173 modulo eight.

Run with no arguments for an offline check from the defining recurrences.
To include the published OEIS tables, pass the two b-file paths in sequence
order, or pass --download. Requires Python 3.10+ and the standard library.
"""

import argparse
from math import comb
from pathlib import Path
from urllib.request import Request, urlopen


# OEIS number, exponent d in A(x) - n^d x, and last index of the reference table.
SEQUENCES = ((393170, 1, 1024), (393173, 2, 512))
RECURRENCE_LIMIT = 64


def residue(n, exponent):
    if n <= 1:
        return 1
    m = n // 2
    if n % 2:
        return 4 if exponent == 1 and m.bit_count() == 1 else 0
    catalan = comb(2 * m - 2, m - 1) // m
    return (catalan if m % 2 else -catalan) % 8


def recurrence_terms(limit, exponent):
    """Solve [x^n] 1/(A(x)-n^d x) = 0 for each new coefficient, over Z."""
    terms = [1]
    for n in range(1, limit + 1):
        # Tentatively set a_n to zero. Its eventual value subtracts a_n
        # from the degree-n reciprocal coefficient without changing earlier ones.
        denominator = terms + [0]
        denominator[1] -= n**exponent
        reciprocal = [1]
        for k in range(1, n + 1):
            reciprocal.append(-sum(denominator[i] * reciprocal[k - i]
                                   for i in range(1, k + 1)))
        terms.append(reciprocal[n])
    return terms


def read_table(text, last_index):
    values = {}
    for line in text.splitlines():
        content = line.partition("#")[0].strip()
        if content:
            index, term = content.split()
            n = int(index)
            if 0 <= n <= last_index:
                if n in values:
                    raise ValueError(f"duplicate b-file entry at index {n}")
                values[n] = int(term)
    for n in range(last_index + 1):
        if n not in values:
            raise ValueError(f"missing b-file entry at index {n}")
    return values


def check_terms(number, exponent, values):
    for n, value in values:
        if value % 8 != residue(n, exponent):
            raise ValueError(f"A{number} disagrees with the mod-8 formula at n={n}")
        is_twice_two_powers = n % 2 == 0 and (n // 2).bit_count() == 2
        if (value % 4 == 2) != is_twice_two_powers:
            raise ValueError(f"A{number} disagrees with the mod-4 criterion at n={n}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bfiles", nargs="*", type=Path,
                        help="local tables in A393170, A393173 order")
    parser.add_argument("--download", action="store_true", help="read both tables from OEIS")
    args = parser.parse_args()
    if args.download and args.bfiles or len(args.bfiles) > 2:
        parser.error("use up to two local table paths or --download")

    for i, (number, exponent, last_index) in enumerate(SEQUENCES):
        terms = recurrence_terms(RECURRENCE_LIMIT, exponent)
        check_terms(number, exponent, enumerate(terms))
        print(f"A{number}: integer recurrence and residue formulas agree for n=0..{RECURRENCE_LIMIT}.")
        if args.download:
            url = f"https://oeis.org/A{number}/b{number}.txt"
            request = Request(url, headers={"User-Agent": "A393170Verifier/1.0 (OEIS sequence verification)"})
            with urlopen(request, timeout=30) as response:
                text = response.read().decode("utf-8")
        elif i < len(args.bfiles):
            text = args.bfiles[i].read_text(encoding="utf-8")
        else:
            continue
        table = read_table(text, last_index)
        for n, term in enumerate(terms):
            if table[n] != term:
                raise ValueError(f"A{number} b-file disagrees with the exact recurrence at n={n}")
        check_terms(number, exponent, table.items())
        print(f"A{number}: b-file agrees with the exact recurrence for n=0..{RECURRENCE_LIMIT} "
              f"and residue formulas for n=0..{last_index}.")


if __name__ == "__main__":
    main()
