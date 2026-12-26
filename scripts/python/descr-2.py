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


# Original descriptor code below | Kept in case of recycleable material

"""
from pathlib import Path

import pandas as pd
import pubchempy as pcp
from rdkit import Chem
from rdkit.Chem import Descriptors, rdMolDescriptors

ROOT = Path(__file__).resolve().parent.parent.parent
INPUT_FILE = ROOT / "data" / "toxins.txt"
OUTPUT_FILE = ROOT / "data" / "toxin_descriptors.csv"


def read_names(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in lines if line.strip()]


def fetch_compound(name):
    compounds = pcp.get_compounds(name, "name")
    if not compounds:
        return None
    c = compounds[0]
    # Newer PubChemPy versions use .smiles; older ones use .isomeric_smiles
    smiles = getattr(c, "smiles", None) or c.isomeric_smiles
    return c.cid, c.molecular_formula, smiles


def calculate_descriptors(mol):
    return {
        "mol_weight": round(Descriptors.MolWt(mol), 2),
        "logp": round(Descriptors.MolLogP(mol), 2),
        "h_donors": rdMolDescriptors.CalcNumHBD(mol),
        "h_acceptors": rdMolDescriptors.CalcNumHBA(mol),
        "tpsa": round(Descriptors.TPSA(mol), 2),
        "rings": rdMolDescriptors.CalcNumRings(mol),
        "rotatable_bonds": rdMolDescriptors.CalcNumRotatableBonds(mol),
        "fraction_csp3": round(rdMolDescriptors.CalcFractionCSP3(mol), 2),
    }


def main():
    rows = []
    failed = []

    for name in read_names(INPUT_FILE):
        print(f"Processing {name}...")
        try:
            record = fetch_compound(name)
            if record is None:
                raise ValueError("no PubChem match")
            cid, formula, smiles = record

            mol = Chem.MolFromSmiles(smiles)
            if mol is None:
                raise ValueError("RDKit could not parse the SMILES")

            row = {"name": name, "cid": cid, "formula": formula}
            row.update(calculate_descriptors(mol))
            rows.append(row)
        except Exception as err:
            print(f"  FAILED: {name} ({err})")
            failed.append(name)

    df = pd.DataFrame(rows)
    df.to_csv(OUTPUT_FILE, index=False)  # overwritten each run, never appended
    print(f"\nWrote {len(df)} rows to {OUTPUT_FILE}")
    if failed:
        print(f"Failed: {', '.join(failed)}")
    print(df.to_string(index=False))


if __name__ == "__main__":
    main() 
"""
# End of original code
