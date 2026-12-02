import pandas as pd
from rdkit import Chem, DataStructs
from rdkit.Chem import rdFingerprintGenerator

# 1. Read the table you already made
table = pd.read_csv("../../data/toxin_descriptors.csv")

# 2. Set up the fingerprint maker
generator = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)

# 3. Make one fingerprint per toxin
names = []
fingerprints = []

for index, row in table.iterrows():
    mol = Chem.MolFromSmiles(row["smiles"])
    fp = generator.GetFingerprint(mol)
    names.append(row["name"])
    fingerprints.append(fp)

# 4. Compare every toxin with every toxin
scores = []

for fp_a in fingerprints:
    row_scores = []
    for fp_b in fingerprints:
        similarity = DataStructs.TanimotoSimilarity(fp_a, fp_b)
        row_scores.append(round(similarity, 3))
    scores.append(row_scores)

# 5. Build the matrix and save it
matrix = pd.DataFrame(scores, index=names, columns=names)
matrix.to_csv("../../data/similarity_matrix.csv")
print(matrix)
