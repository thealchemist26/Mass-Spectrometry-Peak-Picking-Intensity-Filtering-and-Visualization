"""Mass Spectrometry Peak Picking, Intensity Filtering, and Visualization v1.1

Usage: python ms_peak_filter_plot.py Test.xlsx --target-mz 411 --threshold 100000
"""
import argparse

import matplotlib.pyplot as plt
import pandas as pd

__version__ = "1.1"


def load_data(file_path):
    """Load m/z (first column) and intensity (second column) from an Excel file."""
    df = pd.read_excel(file_path).iloc[:, :2]
    df.columns = ['m/z', 'Intensity']
    return df.astype(float)


def peak_picking(df, target_mz, tolerance=0.5):
    """Keep the points within tolerance (Da) of a target m/z value."""
    return df[(df['m/z'] >= target_mz - tolerance) & (df['m/z'] <= target_mz + tolerance)]


def intensity_filter(df, threshold=100000):
    """Remove intensities below a threshold."""
    return df[df['Intensity'] >= threshold]


def plot_spectrum(df, mz_min=100, mz_max=600):
    """Plot the spectrum within an m/z range."""
    df_zoomed = df[(df['m/z'] >= mz_min) & (df['m/z'] <= mz_max)]
    plt.figure(figsize=(10, 5))
    plt.plot(df_zoomed['m/z'], df_zoomed['Intensity'], marker='o', markersize=3, color='r', linestyle='-')
    plt.xlabel("m/z")
    plt.ylabel("Intensity")
    plt.title(f"Zoomed-in Mass Spectrometry Data ({mz_min:g}-{mz_max:g} m/z)")
    plt.grid(True)
    plt.show()


def main(argv=None):
    parser = argparse.ArgumentParser(description="Pick points around an m/z value, filter by intensity and plot a spectrum.")
    parser.add_argument("file_path", help="Excel file with m/z and intensity columns")
    parser.add_argument("--target-mz", type=float, default=411, help="m/z to pick (default: %(default)s)")
    parser.add_argument("--tolerance", type=float, default=0.5, help="picking tolerance in Da (default: %(default)s)")
    parser.add_argument("--threshold", type=float, default=100000, help="lowest intensity to keep (default: %(default)s)")
    parser.add_argument("--mz-min", type=float, default=100, help="lowest m/z to plot (default: %(default)s)")
    parser.add_argument("--mz-max", type=float, default=600, help="highest m/z to plot (default: %(default)s)")
    args = parser.parse_args(argv)

    df = load_data(args.file_path)

    picked = peak_picking(df, args.target_mz, args.tolerance)
    picked.to_excel("peakpicked.xlsx", index=False)
    print(f"{len(picked)} points near m/z {args.target_mz:g} saved to 'peakpicked.xlsx'")

    filtered = intensity_filter(df, args.threshold)
    filtered.to_excel("Filtered_Data.xlsx", index=False)
    print(f"{len(filtered)} points at or above {args.threshold:g} saved to 'Filtered_Data.xlsx'")

    plot_spectrum(df, args.mz_min, args.mz_max)


if __name__ == "__main__":
    main()
