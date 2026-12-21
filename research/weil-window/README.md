# Weil positivity on compact windows

Peter Viviani · 21 December 2026 · Research preprint

[Read the 14-page paper (PDF)](weil-window.pdf) · [Read the source on GitHub](weil-window.md) · [Inspect the recorded runs](results) · [File checksums](SHA256SUMS)

**What did the extra calculation settle?** The December 15 draft bounded the form at half-width 0.4. At 0.7 the calculation covered only the first 48 polynomial degrees. A positive answer on those polynomials still leaves infinitely many ways for a function to vary. Sections 3–6 bound all the remaining variation and its interaction with the tested part. The new calculation gives explicit lower bounds on four windows, including 0.7. A bound also holds on every smaller window by restriction.

| Half-width | Even lower bound | Odd lower bound | Recorded calculation |
|---|---:|---:|---|
| 0.4 | 0.0001 | 0.009 | [04](results/04.json) |
| 0.7 | 2 × 10⁻¹³ | 10⁻¹⁰ | [07](results/07.json) |
| 0.9 | 10⁻²⁴ | 10⁻²¹ | [09](results/09.json) |
| log(7)/2 ≈ 0.973 | 10⁻³⁰ | 10⁻²⁷ | [log7](results/log7.json) |

The entries are coefficients multiplying the squared norms in Theorem 1. They can be much smaller than the actual best constants. The calculation uses no list of zeta zeros.

**Where does the method break?** At the largest window, an explicit odd polynomial of degree 57 gives a negative value for an upper comparison covering every constant floor of Lemma 3 with cutoff at most 560. A larger polynomial basis cannot fix this. Keeping the multiplier out to 800 succeeds. Review [the exact vector](results/obstruction.json) and [its direct replay](results/replay.json). The failure concerns the approximation. Theorem 1 bounds the original form positively on the same vector.

**What is a “shadow” here?** Watch the value of the form as a box grows wider. Each visible prime power causes a change in slope. Suzuki's work gives the box identity. Sections 9.1–9.2 give a finite reconstruction with explicit error margins. A decoder given 32 calibrated samples recovers the labels 2, 3, 4 and 5 without a list of locations. Two sufficiently close signals can also look exactly like a single signal at every sampled width. The [worked example](results/shadow.json) checks both outcomes on synthesized inputs. It assumes the smooth background is known. The example measures which information survives observation.

## Reproduce the calculations

Use Python 3 with python-flint for the matrix calculations. The recorded environment used Python 3.9.6 and python-flint 0.6.0. The observation example needs only the standard library. Run from this directory.

```sh
shasum -a 256 -c SHA256SUMS
python3 -B shadow.py
python3 -B replay.py
python3 -B certify.py 04
python3 -B certify.py 07
python3 -B certify.py 09
python3 -B certify.py log7
python3 -B obstruction.py
python3 -B crosscheck.py
```

- [shadow.py](shadow.py) checks rational enclosures, the 32 samples, all 240 local extreme perturbations of the second differences, a grid ambiguity and Bloom’s example. The uniform noise guarantee follows from Proposition 8. Only the display step of rounding exponentials uses floating point.
- [replay.py](replay.py) evaluates the 29 stored dyadic coefficients with alternate quadrature. It never searches for a vector.
- [certify.py](certify.py) checks both parities, including the residual and the complement test. The analytic justifications for the constants and error bounds are in the paper. The prescribed cases stop at log(7)/2. Wider windows require revisiting the arithmetic inputs and the estimates.
- [obstruction.py](obstruction.py) generates a candidate polynomial, then checks its quotient using interval arithmetic.
- [crosscheck.py](crosscheck.py) repeats the four cases and the obstruction search with different quadrature, Bessel anchors and pole coefficients. [Results](results/crosscheck.json). The two calculations share source and the Arb library. This is a sensitivity test.

Each script writes JSON to standard output and raises on a failed check. Versions or platforms can change enclosures, proposed factors and witness coefficients. Compare the tested inequalities. Checksums identify the distributed files.

For an optional PDF rebuild, run `python3 -B render.py weil-window.md local-copy.pdf` with Matplotlib 3.9.4 and ReportLab 4.5.1. The source is Markdown with mathematical notation. The renderer is separate from the numerical checks.

## Scope and review

This is a computer-assisted result on a bounded range. It gives no proof of the Riemann hypothesis. Earlier work already reports positivity beyond the original draft's range. Section 11 and the references identify that work. No priority, peer review, formal verification of this revision or consequence for GHP's physical hypotheses is claimed.

An independent check would be most useful at three points. Check the Fourier and pole normalizations against the explicit formula. Rebuild the parity matrices in a separate implementation with rigorous entry errors. Evaluate the published witness and verify the direction of the comparison in Section 7. The finite observation experiment can be reviewed separately.
