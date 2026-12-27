# Limit laws for Gaussian winding with superlinear variance

Zhouding Liu · 27 December 2026 · AI-assisted preprint without independent peer review.

[PDF](Superlinear.pdf) · [Source](Superlinear.tex) · [Machine-readable statement](result.json) · [Citation](CITATION.cff)

## Question and hypotheses

The first open problem at the end of §2.1 in Buckley and Feldheim, [The winding of stationary Gaussian processes](https://doi.org/10.1007/s00440-017-0816-7), Probability Theory and Related Fields 172 (2018), 583–614, concerns nonlinear variance.

This paper treats winding about zero for a proper complex centered stationary Gaussian process with finite second spectral moment when variance is superlinear and subquadratic. It uses [the companion quadratic-variance paper](https://github.com/ffxrqyzby954-create/Buckley-Feldheim-Gaussian-Winding-Atoms) and [the shifted winding identity](https://github.com/ffxrqyzby954-create/Buckley-Feldheim-Quantitative-Winding-CLT). The three papers distinguish the possible variance regimes.

## Conclusions

1. The centered winding is approximated in mean square on the fluctuation scale by an explicit Gaussian quadratic form. An atom at the spectral mean produces an independent multiplicative factor.
2. Center the spectral measure by its mean and remove any resulting atom at zero. Let $m_j$ be the mass of $[j/T,(j+1)/T)$ for the remaining measure weighted by absolute frequency. A normal limit occurs exactly when there is no atom and $\max m_j/\sqrt{\sum m_j^2}$ tends to zero.
3. All subsequential limits are Gaussian plus a square-summable signed series of centered independent exponentials, with the indicated extra scale in the atomic case. For each fixed atom mass, one process realizes the whole class. Its continuous spectrum can have a compactly supported density.

The proof uses additive energy, the Balog–Szemerédi–Gowers theorem and Freiman's theorem to handle singular spectra without pointwise covariance decay.

Run python3 check.py for finite kernel, variance and spectral-bin checks. The infinite-limit statements require the proofs.

Search terms include Buckley Feldheim nonlinear variance, Gaussian winding number, long memory, normal and nonnormal limits, subsequential universality, Gaussian quadratic forms, second Wiener chaos, Fourier fourth moment and spectral bins.
