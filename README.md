## Zombie Game Scripts

A small collection of Python scripts and data for experimenting with a simple "zombie" classifier / visualization pipeline. This repository contains training/export scripts, dataset CSVs, a serialized model, and a few visualization utilities.

### Contents

- `export_model.py` - Helper to export or convert the trained model for inference or deployment.
- `jaypee.py` - Primary training / experiment script (may train or evaluate the model).
- `zombie_visualization.py`, `zombie_visualization2.py`, `zombie_visualizationfix.py` - Visualization utilities to plot dataset statistics, model outputs, or training curves.
- `zombie_net.pt` - Serialized PyTorch model (trained weights).
- `zombie_training_data.csv`, `zombie_dataset.csv`, `updated_zombie_dataset.csv`, `zombie_dataset (1).csv` - Dataset CSV files used for training and analysis.
- `export_model.py` - (duplicate listed intentionally if present) export helper.

### Requirements

This project was developed with Python and commonly used machine learning libraries. The minimal dependencies are listed in `requirements.txt`. Typical packages include:

- python (3.8+ recommended)
- torch
- pandas
- numpy
- matplotlib
- seaborn

Note: Exact dependency versions are not pinned in this README. If you need a reproducible environment, pin versions in `requirements.txt` or use a lock file.

### Quick setup (Windows PowerShell)

1. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run a visualization (examples):

```powershell
python zombie_visualization.py
python zombie_visualization2.py
python zombie_visualizationfix.py
```

4. Train or evaluate (examples):

```powershell
python jaypee.py
python export_model.py
```

If a script requires command-line arguments, check the top of the script or open it to see usage notes.

### Notes

- The repository includes `zombie_net.pt` which can be used for inference; the exact model architecture is defined in the training script(s).
- Datasets are CSV files in the repository root. Back up or rename files if you modify them.
- If you plan to re-train, confirm paths and hyperparameters inside `jaypee.py` (or the training script you use).

### Contributing

Contributions are welcome. Please open an issue or submit a pull request with a short description of the change.

### License

This project is provided "as-is". Add a license file if you want to clarify reuse terms (suggested: MIT).

---
Small README created automatically. If you'd like, I can add a pinned `requirements.txt` with specific versions or a short example `INFER.md` showing how to run inference with `zombie_net.pt`.
