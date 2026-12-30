# Entanglement distribution over lossy fibre: direct link vs repeater chains

A Monte Carlo study of how fast entangled pairs can be distributed over a long fibre link, comparing a direct link with repeater chains of 2, 4 and 8 segments.

**Scope, stated plainly:** this is a photon-loss abstraction of quantum networking. It does not model superconducting circuits, microwave-optical transduction or quantum memories. It was built as a study project related to the quantum-networking posting, and it is the weakest match of the five projects to a superconducting-circuits background. Treat it as a demonstration of simulation and rate analysis, not as hardware work.

## Result

![Entanglement rate against distance](results/rates.png)

Repeater chains overtake the direct link at roughly 44 to 66 km in this model. Full numbers and limits are in [REPORT.md](REPORT.md).

## Setup

You need Python 3.10 or later.

```bash
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Windows (Git Bash) or macOS/Linux:
source .venv/Scripts/activate   # or: source .venv/bin/activate
pip install -r requirements.txt
```

If PowerShell refuses to run the activation script, run this once and try again:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

## Run

```bash
python run_network.py            # about a minute
python run_network.py --quick    # a few seconds
pytest -q                        # tests
```

Output goes to `results/`: `rates.csv` (one row per distance and repeater count) and `rates.png`.

## Files

```
src/network.py          transmittance, Monte Carlo rate, analytic direct rate
run_network.py          sweep over distance and repeater count; check against analytic; figure
tests/test_network.py   sanity checks (transmittance, Monte Carlo against analytic, input check)
results/                output of the full run
REPORT.md               numbers, method, limits
requirements.txt        packages
UPLOAD.md               which files to upload to GitHub, in order
```

## Model in one paragraph

Each elementary link of length L transmits a photon with probability 10^(−0.2 L / 10). Links are attempted in parallel at a fixed clock rate; a round waits for the slowest link. Entanglement swapping at each tree level succeeds with probability 0.5, and a failed round restarts. There is no quantum memory, so there is no decoherence and no cutoff.
