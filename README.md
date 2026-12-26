# Mass Spectrometry Peak Picking, Intensity Filtering, and Visualization v1.1

## What's new in v1.1
- The script now has the name used in this README, `ms_peak_filter_plot.py`.
- The file name, target m/z, tolerance, threshold and plot range are command-line options, so the script no longer needs editing.
- Added `requirements.txt` and a test.

## Version history

| Version | Files | Changes |
| --- | --- | --- |
| v1.1 | `ms_peak_filter_plot.py` | Changes listed above |
| v1.0 | [`older_versions/v1.0`](older_versions/v1.0) | First version |

## Overview
This Python script processes mass spectrometry data by performing:
- **Peak Picking**: Extracts peaks around a specified m/z value.
- **Intensity Filtering**: Removes low-intensity signals below a threshold.
- **Data Visualization**: Plots mass spectrometry spectra within a chosen m/z range.

## Installation
Ensure you have the required dependencies installed:
```sh
pip install -r requirements.txt
```

## Usage
1. **Prepare Your Data**: Place your mass spectrometry data in an Excel file (e.g., `Test.xlsx`). Ensure it has two columns:
   - `m/z` (Mass-to-charge ratio)
   - `Intensity`

2. **Run the Script**:
```sh
python ms_peak_filter_plot.py Test.xlsx
```

3. **Customize Parameters**:
```sh
python ms_peak_filter_plot.py Test.xlsx --target-mz 411 --tolerance 0.5 --threshold 100000 --mz-min 100 --mz-max 600
```
   The values shown are the defaults.

## Output Files
- `peakpicked.xlsx`: Contains peak-picked data
- `Filtered_Data.xlsx`: Contains intensity-filtered data

## Example Plot
The script generates a plot of the mass spectrometry data within a selected m/z range.

## License
This project is open-source under the MIT License.


