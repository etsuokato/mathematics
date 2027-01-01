# Period and frequency recovery

[Home](../README.md) · [Research map](../RESEARCH-MAP.md) · [BibTeX](../references.bib)

The first paper uses observations at all phases to recover a period group. The second studies how short a single window can be when a polynomial trend obscures a sinusoid. The third allows missing samples at arbitrary known positions.

## Exact period recovery from moving windows under polynomial amplitude distortions

For signals whose zero sets have empty interior, two incommensurable sampling steps with $m+2$ samples each recover the period group from observations at all phases.

[2612.10393v2](https://hexagonmath.org/2612.10393v2) · [PDF](https://hexagonmath.org/pdf/2612.10393v2) · BibTeX `Kato2026Period` · [AI use](../AI-DISCLOSURE.md#kato2026period)

## The cost of short windows in frequency recovery with a polynomial trend

For a sinusoid with a polynomial trend of degree at most $m$, the shortest window that identifies the frequency for every phase has $m+5$ consecutive samples. Theorem 4 gives the limiting minimax frequency error under vanishing bounded noise.

[2612.10553v2](https://hexagonmath.org/2612.10553v2) · [PDF](https://hexagonmath.org/pdf/2612.10553v2) · BibTeX `Kato2026Frequency` · [AI use](../AI-DISCLOSURE.md#kato2026frequency)

## Frequency identification after arbitrary erasures in a polynomial trend

With a polynomial trend of degree at most $m$ and one known erasure, the shortest window that guarantees frequency identification has $10+2\lfloor m/2\rfloor$ sites. For two or more erasures, exact computations and analytic bounds give the sharp threshold through degree seven, and through degree twelve for two erasures.

[2701.00909v1](https://hexagonmath.org/2701.00909v1) · [PDF](https://hexagonmath.org/pdf/2701.00909v1) · BibTeX `Kato2027FrequencyErasures` · [AI use](../AI-DISCLOSURE.md#kato2027frequencyerasures)
