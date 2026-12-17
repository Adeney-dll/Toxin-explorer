# Toxin Explorer

A small cheminformatics pipeline that retrieves known toxins from PubChem, calculates their physicochemical properties, compares their structures, and produces figures. Version 0.5.0 covers small-molecule toxins only, and the project catalogues known compounds. https://doi.org/10.5281/zenodo.25343744

## What it does

Toxin Explorer reads a list of toxin names from `data/toxins.txt` and, for each one, retrieves its structure from PubChem, calculates six physicochemical descriptors with RDKit, measures how structurally similar each toxins is to another in pairs, and generates 2D and 3D structure files. R scripts then turn the results into comparison charts and a similarity heatmap.


This pipeline was assembled as a way to understand the application of python in cheminformatics.

**Outputs**
- `data/toxin_descriptors.csv`: one row per toxin, with its PubChem CID,
  formula, SMILES string and six descriptors
- `data/similarity_matrix.csv`: pairwise structural similarity (Tanimoto
  scores from 0 to 1)
- `images/`: 2D structure drawings and R figures
- `data/3d_sdfs`: predicted 3D structures, which can be opened in a
  molecular viewer such as Avogadro

## Toxins covered

### Tetrodotoxin
- **PubChem CID:** 11174599
- **Formula:** C11H17N3O8
- **Source:** Isolated from pufferfish, and has since been found in numerous other marine organisms and a few terrestrial species [4].


    Bacteria are thought to be the original producers. More than 150 species of Tetrodotoxin [TTX]-producing bacteria have been identified, indicating that bacteria are the primary producers of TTX in nature [5].


- **Target:** It selectively blocks the action potentials of voltage-gated sodium channels along nerves, skeletal and cardiac muscle membranes. In other words, it blocks the channel, which stops nerves from firing [4].

### Batrachotoxin
- **PubChem CID:** 6324647
- **Formula:** C31H42N2O6
- **Source:** Found in frogs of the genus Phyllobates, birds in the genera Pitohui and Ifrita, and beetles in the genus Choresine [6].


    The animals don't make it themselves. Neither poison frogs nor poison birds can synthesize batrachotoxin [BTX], and must obtain it from dietary sources.


    Choresine beetles are described as a putative source, so the beetle link is a likely explanation, not a settled one [6].


- **Target:** It binds to voltage-gated sodium channels, reducing their ion selectivity and preventing pore closure, which renders them unable to produce action potentials. So it forces the channel open, the opposite of TTX. Its binding site is at the inner pore of the channel.

### Saxitoxin
- **PubChem CID:** 56947150
- **Formula:** C10H17N7O4
- **Source:** An alkaloid isolated from marine dinoflagellates and cyanobacteria that causes paralytic shellfish poisoning.
- **Target:** A marine guanidinium toxin and voltage-gated sodium channel blocker.

## Results

### Descriptors

Calculated with RDKit from each toxin's PubChem isomeric SMILES.
Full-precision values are in `data/toxin_descriptors.csv`.

| Toxin | Mol. weight | LogP | H-bond donors | H-bond acceptors | TPSA | Rings |
|---|---|---|---|---|---|---|
| Tetrodotoxin | 319.27 | -5.52 | 8 | 11 | 190.25 | 5 |
| Batrachotoxin | 538.69 | 3.55 | 3 | 7 | 104.25 | 8 |
| Saxitoxin | 299.29 | -3.85 | 6 | 10 | 184.81 | 3 |

- **Mol. weight:** molecular mass in g/mol
- **LogP:** a calculated measure of how fat-soluble versus water-soluble
  the molecule is (RDKit's `MolLogP`)
- **H-bond donors / acceptors:** RDKit's counts of hydrogen-bond donor
  and acceptor sites
- **TPSA:** topological polar surface area, in square angstroms
- **Rings:** number of rings in the structure

Observations from this table:
- Batrachotoxin has the highest molecular weight and the only positive LogP.
- Tetrodotoxin has the lowest LogP and the highest TPSA.

![LogP bar chart](images/logp_barchart.png)
![Molecular weight bar chart](images/molweight_barchart.png)

### Structural similarity

Each toxin was converted to a Morgan fingerprint (radius 2, 2048 bits) and every pair was scored with the Tanimoto coefficient (0 = no shared features, 1 = identical).

|               | Tetrodotoxin | Batrachotoxin | Saxitoxin |
| ------------- | ------------ | ------------- | --------- |
| Tetrodotoxin  | 1.000        | 0.084         | 0.203     |
| Batrachotoxin | 0.084        | 1.000         | 0.128     |
| Saxitoxin     | 0.203        | 0.128         | 1.000     |

All three toxins score low against each other. This measures similarity of chemical structure only. It does not say whether two toxins act in the same way.

![Similarity heatmap](images/similarity_heatmap.png)

### 2D structures
<img src="images/2d_png/batrachotoxin_2d.png" alt="batrachotoxin" width="800">
<img src="images/2d_png/saxitoxin_2d.png" alt="saxitoxin" width="800">
<img src="images/2d_png/tetrodotoxin_2d.png" alt="tetrodotoxin" width="800">

### 3D structures

3D structures are generated for each toxin (hydrogens added, shape built with RDKit and refined with the MMFF force field) and saved as SDF files in `data/3d_sdfs`. They are predicted shapes of the neutral form, not measured structures.


## Project structure

```
toxin-explorer/
├── README.md
├── .gitignore
├── data/
│   ├── toxins.txt                input: one toxin name per line
│   ├── toxin_descriptors.csv     output: CIDs, SMILES and descriptors
│   ├── similarity_matrix.csv     output: pairwise Tanimoto scores
│   ├── notes.md                  single file for project related jotting
│   ├── code-explain.md           single file for code related jotting
│   └── 3d_sdfs/
|       ├── batrachotoxin_3d.sdf      3D SDF file
│       ├── saxitoxin_3d.sdf          3D SDF file
│       └── tetrodotoxin_3d.sdf       3D SDF file
├── images/
│   ├── 2d_png                    2D structure drawings
│   ├── logp_barchart.png         R figure
│   ├── molweight_barchart.png    R figure
│   └── similarity_heatmap.png    R figure
└── scripts/
    ├── python/
    │   ├── toxin_fetcher.py      single-toxin PubChem lookup (first test)
    │   ├── descriptors.py        reads toxins.txt, writes toxin_descriptors.csv (original script)
    │   ├── descr-2.py            reads toxins.txt, writes toxin_descriptors.csv (simplified script)
    │   ├── similarity.py         writes similarity_matrix.csv
    │   ├── diags.py              writes 2D images
    │   └── plot-3D.py            writes 3D SDF files
    └── R/
        └── plot-v.R                reads the two CSVs, writes the figures
```

Run order matters: `descriptors.py` and/or `descr-2.py` creates the CSV that `similarity.py`,
`diags.py`, `plot-3D.py` and the R script all read.

## Installation

Tested on Windows (Git Bash) with Python 3.13.3.

```bash
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
```

R packages: `ggplot2`, `readr`, `tidyr`.

## How to run

Run the Python scripts from `scripts/python`, in this order:

```bash
cd scripts/python
python descriptors.py
python similarity.py
python diags.py
python plot-3D.py
```

`descriptors.py` must run first, because the other scripts read its CSV. Then open the project in RStudio and run the R script `scripts/R`. It reads the two CSV files and saves the figures to `images/`.

To use your own compounds, edit `data/toxins.txt` (one name per line) and run the scripts again. Names PubChem cannot find are skipped, and a message is printed.

## Limitations

- Only three toxins are included, which is too few for statistical conclusions.
- Structural similarity (Tanimoto on Morgan fingerprints) does not imply similar biological action.
- Descriptors are RDKit calculations, not measurements. Other tools give different values; for example PubChem's own predicted LogP for tetrodotoxin differs from RDKit's.
- A name search takes the first PubChem match, so each CID should be checked against PubChem.
- 3D structures are predicted conformations of the neutral form. Some toxins are charged under physiological conditions.
- Version 0.5.0 handles small molecules only. Peptide and protein toxins are not supported.


## License

Released under the MIT License (see `LICENSE`). Data derived from PubChem
remain subject to PubChem's terms of use.

## How to cite

If you use Toxin Explorer, please cite:

Fatuyi-Adene, A. D. (2026). *Toxin Explorer* [Software]. Zenodo.
https://doi.org/10.5281/zenodo.25343744

## References

1. PubChem: https://pubchem.ncbi.nlm.nih.gov (CIDs 11174599, 6324647, 56947150)

2. RDKit documentation: https://rdkit.org/docs/

3. PubChemPy documentation: https://pubchempy.readthedocs.io

4. Katikou, P., Gokbulut, C., Kosker, A. R., Campàs, M., & Ozogul, F. (2022). An updated review of tetrodotoxin and its peculiarities. _Marine Drugs_, _20_(1), 47. https://doi.org/10.3390/md20010047

5. Zhang, X., Qiao, K., Cui, R., Xu, M., Cai, S., Huang, Q., & Liu, Z. (2024). Tetrodotoxin: the State-of-the-Art Progress in Characterization, detection, biosynthesis, and transport Enrichment. _Marine Drugs_, _22_(12), 531. https://doi.org/10.3390/md22120531

6. Dumbacher, J. P., Wako, A., Derrickson, S. R., Samuelson, A., Spande, T. F., & Daly, J. W. (2004). Melyrid beetles (Choresine): A putative source for the batrachotoxin alkaloids found in poison-dart frogs and toxic passerine birds. _Proceedings of the National Academy of Sciences_, _101_(45), 15857–15860. https://doi.org/10.1073/pnas.0407197101
