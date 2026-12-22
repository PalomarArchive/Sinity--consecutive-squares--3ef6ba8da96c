# Consecutive squares in disjoint rectangles

[Paper (PDF)](paper/consecutive-squares.pdf) · [Statement](Challenge.lean) · [Lean proof](Solution.lean) · [Provenance](formalization.yaml) · [Original question](https://mathoverflow.net/questions/332294) · [Left to Solve submission](https://github.com/lefttosolve2/open-math-agents/pull/331009)

[Hexagon 2612.05604](https://hexagonmath.org/2612.05604) · [Diderot](https://projectdiderot.com/papers/de4ef3ee-3abe-47b6-969a-f8d2bcb3fb62). The PDF in this repository has a newer layout. Its content is the same as that of the version on Hexagon and Diderot.

Take exactly one square of each side length from 1 through *n*. Bernardo Recamán Santos asked whether, for some *n* greater than two, these squares can be split into at least two groups, each containing at least two squares and each tiling a rectangle.

**Yes, for every sufficiently large *n*.** The proof is checked in Lean. It gives no practical estimate of the smallest example.

<p align="center"><img src="paper/block.svg" width="420" alt="A block of 25 squares of consecutive sizes, 46 to 70, with pale gaps along the edges"></p>

One building block: every size from 46 to 70 appears once. The pale gaps are later filled with smaller squares.

## How the construction works

A difficulty with filling a gap is that a square of the right size might already be in use. We set aside tiled rectangles with a square attached along one whole edge. Removing that square shortens its rectangle while preserving a valid tiling.

The remaining large sizes are arranged in grids with narrow gaps at the edges, and the gaps are filled with distinct smaller squares taken from perfect squared rectangles. Finally, for each unused size we put one square in the middle of a new board and borrow the surrounding squares from the reserves. The arithmetic of the construction guarantees that each borrowed square is available and requested only once.

## Verification

`Challenge.lean` states the result with real coordinates: each group lies in its rectangle, the squares have pairwise disjoint interiors, and the areas agree. `Solution.lean` proves `Consecutive.all_large` (every sufficiently large *n*) and `OMA.solution` (some *n* > 2). The repository pins Lean and Mathlib 4.37.1.

```sh
lake exe cache get
lake build
lake env comparator comparator.json   # or the Palomar submission workflow
```

Comparator accepted the solution locally with the Lean kernel, con-ron and NanoDa, using only `propext`, `Classical.choice` and `Quot.sound`. The single-file version of the same proof also passed the [Left to Solve checker](https://github.com/lefttosolve2/open-math-agents/actions/runs/50759479981).

`python3 paper/verify.py` independently checks the finite inputs (square templates and donor rectangles) with exact integers and the standard library only.

## Sources and contributions

- Bernardo Recamán Santos posed the question in 2019. The definition of `Tiles` and the existential statement are max-otc's Left to Solve formalization.
- Square templates come from Stuart Anderson's catalogues of simple perfect squared squares, orders 27, 28 and 29.
- Sinity directed the project. OpenAI Codex (GPT-6.3 Astra) and Anthropic Claude (Fable 5.2) developed the mathematics; Codex agents produced the Lean proof, checker, text and figures. No human mathematical review is claimed, and no claim of historical priority is made.

The whole repository, including the paper, is licensed under Apache-2.0 (`LICENSE`). The paper is also available under CC BY 4.0 (`NOTICE`).
