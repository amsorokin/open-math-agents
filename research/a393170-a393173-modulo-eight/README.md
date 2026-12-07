# The first differing binary digit of OEIS A393170 and A393173

Paul D. Hanna defines two integer power series $A_d(x)=\sum_{n\ge0}a_d(n)x^n$, with $d=1$ for A393170 and $d=2$ for A393173. Both have constant term one and satisfy

$$
[x^n]\frac{1}{A_d(x)-n^d x}=0\qquad(n\ge1).
$$

Shunpei Shimizu proved that the two series agree modulo four and noted that they differ modulo eight already at index three. The congruences below identify every index at which they differ modulo eight. [OEIS A393170](https://oeis.org/A393170) · [OEIS A393173](https://oeis.org/A393173) · [Shimizu, *The coefficients of OEIS A393170 and A393173 modulo 4*, Theorem 1 and Remark 8](https://doi.org/10.5281/zenodo.23455285)

## Theorem

Let $E(t)=(1+\sqrt{1+4t})/2$, the unique integral series with constant term one satisfying $E^2-E=t$. Then, coefficientwise modulo eight,

$$
\begin{aligned}
A_2(x)&\equiv E(x^2)+x,\\
A_1(x)&\equiv E(x^2)+x+4x\bigl(E(x^2)-1\bigr).
\end{aligned}
$$

In particular $a_1(n)-a_2(n)$ is congruent to four exactly when $n=2^j+1$ for an integer $j\ge1$. At every other index the difference is zero modulo eight.

## Proof

Work in $(\mathbb Z/8\mathbb Z)[[x]]$. The diagonal conditions determine each coefficient uniquely. Indeed, if two candidate series with constant term one first differ by $c x^n$ modulo $x^{n+1}$, the corresponding reciprocals after subtracting $n^d x$ differ by $-c x^n$ modulo $x^{n+1}$. This follows by taking the difference of the two reciprocals. Hence it suffices to check the proposed series. The integral series $E$ exists because $B=E-1$ is determined recursively by $B=t-B^2$ with $B(0)=0$.

Write $t=x^2$. For both candidates the denominator is $E(t)+xT(t)$. For $d=2$ we have $T=1-n^2$, and for $d=1$ we have $T=1-n+4(E-1)$.

**Even indices.** For even $n$, each $T$ is an odd constant plus a multiple of four. Hence $T^2=1$ modulo eight. Multiplying above and below by $E-xT$ gives

$$
\frac{1}{E+xT}=\frac{E-xT}{E^2-tT^2}=1-\frac{xT}{E}.
$$

Its positive even coefficients vanish. For $d=2$ and odd $n$ we also have $T=0$ modulo eight, so the reciprocal $1/E(t)$ has no odd powers of $x$. This completes the verification for $A_2$.

**Odd indices for $d=1$.** Write $n=2m+1$. Then $T=4(E-1)-2m$ has even coefficients and $T^3=0$ modulo eight. In the geometric expansion of $(E+xT)^{-1}$ the terms of odd degree in $x$ therefore sum to $-xT/E^2$. Set $D(t)=E(t)^{-2}$. The diagonal coefficient that we must show vanishes is

$$
[t^m]\bigl(2mD-4(E-1)D\bigr).
$$

Since $[t^m]tD'=m[t^m]D$, it suffices to prove $2tD'=4(E-1)D$ modulo eight. Formal differentiation over the integers gives $(2E-1)E'=1$. Using $t=E(E-1)$ yields

$$
2tD'=-4(E-1)D E'\equiv4(E-1)D\pmod8,
$$

because $E'\equiv1\pmod2$. This also covers $m=0$ and finishes the diagonal check.

Finally, over $\mathbb F_2$, the series $B=E-1$ satisfies $B=t+B^2$. Its unique zero-constant-term solution is $\sum_{k\ge0}t^{2^k}$, as squaring shifts the summation by one place. Thus $4xB(x^2)$ has coefficient four precisely at the asserted indices. At a positive even index $2m$ both sequences have the common residue $(-1)^{m-1}\binom{2m-2}{m-1}/m$, the integer signed Catalan coefficient of $E$. The coefficients at indices zero and one are both one.

## Reproduce the numerical check

Run `python3 verify.py` for the offline check of the defining recurrence through index 64 for each sequence. Run `python3 verify.py --download` to compare with both OEIS tables. The formulas agree with every listed value, through index 1024 for A393170 and 512 for A393173. The coefficient argument above applies to all indices. [Table for A393170](https://oeis.org/A393170/b393170.txt) · [Table for A393173](https://oeis.org/A393173/b393173.txt)

Related work on diagonal inversion and congruences includes Lien-Hung Su's treatment of A393170. [Su, *Congruence Structures and Diagonal Inversion in Formal Generating Functions*](https://doi.org/10.5281/zenodo.23564835)
