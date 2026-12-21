# Observability of corner-glued cubic grids

**Peter Viviani · 21 December 2026 · Research preprint**

[Read the 12-page PDF](paper.pdf) · [LaTeX manuscript](main.tex) · [Markdown manuscript](paper.md) · [Reproduce the calculations](verify.py) · [Checksums](SHA256SUMS)

A field lives on five interlocking cubes. Imagine watching the shared center, every corner and the sum on each wall. Could two different fields give the same readings forever? Yes. Section 4 gives a pattern that can be drawn by hand. Sections 5 and 6 show exactly where to take extra readings to distinguish all fields.

## Results

The dynamics are linear. A step applies $T=aI+bL$ with $b\ne0$, where $L$ is the combinatorial Laplacian. Face readings include all nine sites on each face. All statements about exact recovery assume noiseless real-valued data.

| Question | Result | Where to check |
|---|---|---|
| How many standard readings in time are useful? | Times 0 and 1 capture everything these channels can ever see. | Theorem 1 |
| How much remains invisible? | On $n$ rooms, $5n+d$ dimensions. The integer $d$ is the nullity of the signed circuit matrix. | Sections 2–4 |
| How can we recover the missing part? | Use $3n+d$ edge midpoints and repeat $2n$ of those readings. Both costs are minimal. | Theorem 2 |
| What changes under rewiring? | On doubled connected loopless 4-regular bases every value from 0 to $n+1$ occurs for $d$. The maximizing transition system is unique when the base is simple and 4-edge-connected. | Lemma 4 and Theorem 5 |
| What happens on the five actual cubes? | The standard channels recover 80 of 111 dimensions. A schedule of 21 extra sites and ten repeats brings the rank to 111. One specified substitution drops it to 110. | Sections 9–10 |

The five-cube arrangement called PENTORA is the **most difficult case to observe** among 12,762,815,625 labeled ways to pair the incident ends of the same doubled five-room graph. These are abstract pairings. Only the motivating example requires a geometric realization. Its six additional hidden dimensions can be written as flows around triangles of rooms.

## Reproduce the checks

From this directory use Python 3.9 or later and a C++17 compiler. The checks use the standard libraries and need no network, data files beyond this directory or Python packages. Set `CXX` to a compiler executable if necessary.

```sh
shasum -a 256 -c SHA256SUMS
python3 -B verify.py
```

The runner builds the binaries in a temporary directory. It compares parsed JSON values and text lines with four saved outputs. The exact integers and fractions are primary. The decimal fields are for convenience.

| Program | Saved output | Independent check or control |
|---|---|---|
| [certify.py](checks/certify.py) | [physical.json](checks/results/physical.json) | Constructs the grid with [exact coordinates](checks/geometry.py), tests a second [sensor basis](checks/sites.py), checks the one-site failure and timing bound, and tests all 288 ordered systems by direct matrix ranks. |
| [placement_count.py](checks/placement_count.py) | [schedules.json](checks/results/schedules.json) | Counts valid unordered placements by exact aggregation of local row spaces, including the choices of repeats. |
| [wirings.cpp](checks/wirings.cpp) | [wirings.txt](checks/results/wirings.txt) | Compares circuit contraction with direct flow elimination on 7,962,624 pairings in a restricted family. |
| [transitions.cpp](checks/transitions.cpp) | [transitions.txt](checks/results/transitions.txt) | Counts all labeled systems by orbit weights. Checks the restricted family and independently counts orbits by Burnside's lemma. |

## Reading the evidence

* Theorem 5 proves uniqueness without the census. The full histogram is computer-assisted. The orbit count alone cannot certify each bin.
* For uniform choices of 21 of the 60 edge midpoints and ten of those 21 to revisit, the success probability is about 0.01782%. Even 200 independent attempts give about a 96.5% chance of no successes. That random control is weak.
* Proposition 3 treats bounded noise on the extra readings when the visible component is already known exactly. The optimal lag of 16 applies to one component and one update. The stability of full reconstruction with noisy standard readings remains open here.
* The geometry sets the measurement problem. An equivalent matrix implementation gives the same answer. These results do not establish a learning, memory, privacy or physical sensing advantage.

## Manuscript status

This is a public draft for independent review. Section 12 lists related work and the role of AI assistance. Priority and peer review remain open. The GitHub release does not constitute an arXiv submission.

The single-file [main.tex](main.tex) uses standard LaTeX packages. It passed structural checks. The offline TeX installation lacked its format bundle, so a full TeX build remains to be checked. With a complete TeX installation, run `pdflatex main.tex` twice. The supplied PDF was separately rendered from [paper.md](paper.md) using [render.py](render.py) with Matplotlib and ReportLab. The mathematical checks do not use the PDF renderer.
