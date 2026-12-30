# Report: entanglement distribution over lossy fibre, direct link vs repeater chains

## Question

Over a total distance L, at what length does a chain of repeaters distribute entangled pairs faster than a direct link, in an idealised photon-loss model?

## Method

- **Transmittance:** eta(L) = 10^(−0.2 · L / 10) for fibre at 0.2 dB/km.
- **Direct link:** one link of length L, rate = attempts × eta(L). Attempt clock: 1 MHz (assumed).
- **Repeater chain with n segments (n = 2, 4, 8):** segments of length L/n attempted in parallel, each succeeding with probability eta(L/n). A round waits for the slowest segment. Entanglement swapping over log2(n) tree levels, each succeeding with probability 0.5; a failed round restarts.
- **No quantum memory:** no decoherence, no cutoff, and swaps take no time.
- **Monte Carlo:** 2000 successful end-to-end pairs per point, seed 2026. Distances 20 to 200 km in steps of 20 km.
- **Check:** the Monte Carlo direct link at 40 km and 120 km agrees with the analytic rate within 1.1% (20,000 successes each).

## Numbers (from `results/rates.csv`, pairs per second)

| Distance (km) | Direct (1 segment) | 2 segments | 4 segments | 8 segments |
|---|---|---|---|---|
| 40 | 1.57e5 | 1.43e5 | 9.43e4 | 5.62e4 |
| 80 | 2.44e4 | 5.69e4 | 5.35e4 | 3.90e4 |
| 120 | 4.00e3 | 2.12e4 | 3.22e4 | 2.92e4 |
| 160 | 633 | 8.35e3 | 1.99e4 | 2.18e4 |
| 200 | 99.9 | 3.41e3 | 1.26e4 | 1.66e4 |

Crossover, where the repeater rate passes the direct rate (linear interpolation between 20 km grid points): about 44 km for 2 segments, 56 km for 4 segments and 66 km for 8 segments.

## Reading

- The direct link falls by a factor of about 1,600 between 40 and 200 km, because the transmittance is exponential in length.
- Repeater chains fall much more slowly. At 200 km, 8 segments give about 170 times the direct rate.
- The crossover distance does not depend on the attempt clock, because both rates scale linearly with it. The absolute rates do.

## Limits

- **Photon loss only.** No detector dark counts, no imperfect source, no fidelity or entanglement quality. The rates are not fidelity-adjusted.
- **No quantum memory.** Real repeaters must store entanglement while other segments succeed. Memory decoherence would lower the rates of long chains, and the chains here are optimistic for that reason.
- **Swap success 0.5 and an assumed 1 MHz clock.** Both are round numbers chosen for illustration, not measured values.
- **Swaps take no time** and no classical communication delay is modelled.
- **Not a superconducting-circuit model.** The posting concerns superconducting circuits, where the physics (microwave links, transduction to optical fibre) is different. This project does not address that.

## Next step (if continued)

Add a memory with finite coherence time and a cutoff, and find how the crossover moves. Replacing the fibre channel with a superconducting microwave link and transducer would connect the model to the posting directly.
