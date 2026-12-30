# Upload to GitHub (browser)

Create a **private** repository named `quantum-network-entanglement` on your account (faateemz), then upload through **Add file → Upload files**. Check each folder on GitHub afterwards.

## Files to upload

1. In the repository root:
   - `README.md`
   - `REPORT.md`
   - `run_network.py`
   - `requirements.txt`
   - `UPLOAD.md` (optional; you may delete it after upload)
2. In a folder named `src`: `src/network.py` (create the folder by typing `src/placeholder.txt` as a new file first, then delete the placeholder).
3. In a folder named `tests`: `tests/test_network.py`.
4. In a folder named `results`:
   - `results/rates.csv`
   - `results/rates.png`

## Check after upload

The README should show the rate figure. A broken image means the `results` folder is missing or misnamed.

## Run on your laptop

Follow the **Setup** and **Run** sections of the README. Confirm that `results/rates.csv` matches the table in REPORT.md.
