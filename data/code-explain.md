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

- **`pd.read_csv`** is the reverse of `to_csv`: it loads the CSV back into a table.
- **`GetMorganGenerator(radius=2, fpSize=2048)`** creates the fingerprint maker. `radius=2` means "look at each atom and the atoms up to two bonds away," and `fpSize=2048` is the length of the 1s-and-0s string.
- **`for index, row in table.iterrows()`** goes through the table one row at a time, like your earlier loop over names. `row["smiles"]` picks out that row's SMILES.
- **A loop inside a loop** is the new idea. The outer loop picks one toxin, `fp_a`. The inner loop goes through every toxin as `fp_b`, so each toxin is compared with all the others, including itself. With 3 toxins that is 3 × 3 = 9 scores, which is the 3×3 matrix.