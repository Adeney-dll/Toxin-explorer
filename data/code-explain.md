### Descriptor -- Descr-2.py

- `open("data/toxins.txt")` opens the file. The path is relative to where you run the command, so run it from the repo root.
- `with ... as f` means "open it, call it `f`, and close it automatically when I'm done."
- `f.read()` returns the whole file as one string, `"tetrodotoxin\nbatrachotoxin\nsaxitoxin\n"`, where `\n` means "new line."
- `.splitlines()` cuts that string into a list, one item per line.
- **`with open(...) as f`** opens the file, and `f.read().splitlines()` turns it into a list of names, such as `['tetrodotoxin', 'batrachotoxin', 'saxitoxin']`. It does the same job as your hardcoded list.
- **`all_results = []`** creates an empty list. Each time through the loop, `all_results.append(row)` adds one toxin's results to it.
- **`row = { ... }`** is a **dictionary**: labelled values, written as `"label": value`. One dictionary per toxin means one row in the table, and the labels become the column names.
- **`try: ... except Exception as e:`** means "try this, and if anything goes wrong, print the problem and carry on with the next toxin instead of crashing."

The last two lines, `pd.DataFrame(all_results)` and `.to_csv(...)`, turn the list of dictionaries into a table and save it as a file.


### similarity.py
python

```python
import pandas as pd
from rdkit import Chem, DataStructs
from rdkit.Chem import rdFingerprintGenerator
```

Loads the tools: `pandas` for tables, `Chem` for molecules, `DataStructs` for comparing fingerprints, and `rdFingerprintGenerator` for making them.

python

```python
table = pd.read_csv("../../data/toxin_descriptors.csv")
```

Loads your Stage 5 CSV back into a table. `table` now holds three rows, with columns including `name` and `smiles`.

python

```python
generator = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)
```

Creates the fingerprint maker. It is a tool you will use later, not a fingerprint yet. `radius=2` means each atom is described together with its neighbours up to two bonds away. `fpSize=2048` is the number of slots.

python

```python
names = []
fingerprints = []
```

Two empty lists. Each toxin's name will go in `names` and its fingerprint in `fingerprints`, in the same order. Position 0 in both lists is tetrodotoxin, position 1 is batrachotoxin, and so on.

python

```python
for index, row in table.iterrows():
    mol = Chem.MolFromSmiles(row["smiles"])
    fp = generator.GetFingerprint(mol)
    names.append(row["name"])
    fingerprints.append(fp)
```

Goes through the table one row at a time. `iterrows()` gives two things for each row: its number (`index`, which we don't use) and its contents (`row`). Inside the loop it does four things: it converts the SMILES to an RDKit molecule, makes a fingerprint from it, then adds the name and the fingerprint to the two lists.

python

```python
scores = []

for fp_a in fingerprints:
    row_scores = []
    for fp_b in fingerprints:
        similarity = DataStructs.TanimotoSimilarity(fp_a, fp_b)
        row_scores.append(round(similarity, 3))
    scores.append(row_scores)
```

This is the nested loop. The outer loop picks one toxin as `fp_a`. For that toxin, the inner loop picks every toxin as `fp_b`, scores the pair, and collects the three scores in `row_scores`. When the inner loop finishes, that finished row goes into `scores`. Traced out:

|Outer (`fp_a`)|Inner (`fp_b`)|Score added|
|---|---|---|
|tetrodotoxin|tetrodotoxin|1.000|
|tetrodotoxin|batrachotoxin|0.084|
|tetrodotoxin|saxitoxin|0.203|

That is the first row. Then `fp_a` moves to batrachotoxin and the same thing repeats. At the end, `scores` is a list of three lists (a "list of lists"), which is the same shape as your matrix.

python

```python
matrix = pd.DataFrame(scores, index=names, columns=names)
matrix.to_csv("../../data/similarity_matrix.csv")
print(matrix)
```

Turns the list of lists into a table. `index=names` labels the rows and `columns=names` labels the columns, which is why the toxin names appear on both axes. Then it saves and prints it.
