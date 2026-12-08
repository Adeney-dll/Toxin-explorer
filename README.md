# Toxin Explorer

A small cheminformatics pipeline that fetches known toxins from PubChem, calculates their molecular properties, compares their structures, and produces figures. Version 0.90 covers small molecule toxins only and catalogues known compounds.

## What it does

(TODO: a short paragraph in your own words)

## Toxins covered

### Tetrodotoxin
- **Source:** TODO
- **Target:** TODO
- **What the numbers show:** TODO

### Batrachotoxin
- **Source:** TODO
- **Target:** TODO
- **What the numbers show:** TODO

### Saxitoxin
- **Source:** TODO
- **Target:** TODO
- **What the numbers show:** TODO

## Results

### Descriptors
(TODO: link to data/toxin_descriptors.csv and explain the columns)

![LogP bar chart](images/logp_barchart.png)
![Molecular weight bar chart](images/molweight_barchart.png)

### Structural similarity
![Similarity heatmap](images/similarity_heatmap.png)

### 2D structures
![Tetrodotoxin](images/tetrodotoxin_2d.png)
(TODO: the same for the other two)

### 3D structures
3D structures are generated for each toxin and saved as SDF files in
`data/`. They can be opened in a molecular viewer such as Avogadro.
These are predicted shapes of the neutral form, not measured structures.

## Installation

Tested on Windows (Git Bash) with Python 3.13.3.

```bash
python -m venv venv
source venv/Scripts/activate
pip install rdkit pubchempy pandas matplotlib
```

R packages: `ggplot2`, `readr`, `tidyr`.

## How to run

Run the Python scripts from `scripts/python`, in this order:

```bash
cd scripts/python
python descriptors.py
python similarity.py
python draw.py
python make_3d.py
```

Then open the R project in RStudio and run the plotting script (TODO: its path).

To use your own compounds, edit `data/toxins.txt` (one name per line).

## Limitations

(TODO: see below)

## References

(TODO)