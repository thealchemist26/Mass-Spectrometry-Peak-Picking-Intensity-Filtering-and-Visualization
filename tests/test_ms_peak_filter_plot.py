"""Run with `python -m pytest tests`."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import ms_peak_filter_plot as ms


def test_picks_and_filters_a_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    pd.DataFrame({"A": [150, 410.4, 410.5, 411, 411.5, 411.6], "B": [2e5, 1, 2, 1e5, 3, 9e4]}).to_excel("in.xlsx", index=False)
    ms.main(["in.xlsx"])
    assert pd.read_excel("peakpicked.xlsx")["m/z"].tolist() == [410.5, 411, 411.5]
    assert pd.read_excel("Filtered_Data.xlsx")["m/z"].tolist() == [150, 411]
