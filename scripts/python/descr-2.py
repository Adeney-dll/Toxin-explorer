import pubchempy as pcp
import pandas as pd
from rdkit import Chem
from rdkit.Chem import Descriptors, rdMolDescriptors

# 1. Read the toxin names from the text file
with open("../../data/toxins.txt") as f:
    toxin_names = f.read().splitlines()

# 2. An empty list to collect one row of results per toxin
all_results = []

# 3. Loop over each toxin
for name in toxin_names:
    print(f"Processing {name}...")

    try:
        results = pcp.get_compounds(name, 'name')
        smiles = results[0].smiles
        mol = Chem.MolFromSmiles(smiles)

        row = {
            "name": name,
            "cid": results[0].cid,
            "formula": results[0].molecular_formula,
            "smiles": smiles,
            "mol_weight": Descriptors.MolWt(mol),
            "logp": Descriptors.MolLogP(mol),
            "h_donors": rdMolDescriptors.CalcNumHBD(mol),
            "h_acceptors": rdMolDescriptors.CalcNumHBA(mol),
            "tpsa": Descriptors.TPSA(mol),
            "rings": rdMolDescriptors.CalcNumRings(mol),
        }
        all_results.append(row)

    except Exception as e:
        print(f"Could not process {name}: {e}")

# 4. Turn the list into a table and save it
table = pd.DataFrame(all_results)
table.to_csv("../../data/toxin_descriptors.csv", index=False)
print(table)
