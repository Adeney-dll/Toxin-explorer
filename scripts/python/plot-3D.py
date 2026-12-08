import pandas as pd
from rdkit import Chem
from rdkit.Chem import AllChem

table = pd.read_csv("../../data/toxin_descriptors.csv")

for index, row in table.iterrows():
    name = row["name"]
    mol = Chem.MolFromSmiles(row["smiles"])
    print(f"\n{name}: {mol.GetNumAtoms()} atoms before adding hydrogens")

    # Step 1: add hydrogens
    mol = Chem.AddHs(mol)
    print(f"{name}: {mol.GetNumAtoms()} atoms after adding hydrogens")

    # Step 2: build a 3D shape
    result = AllChem.EmbedMolecule(mol, randomSeed=42)
    if result == -1:
        print(f"Could not build a 3D shape for {name}")
        continue

    # Step 3: clean up the shape
    status = AllChem.MMFFOptimizeMolecule(mol, maxIters=2000)
    print(f"{name}: optimization status = {status}")

    # Step 4: save as an SDF file
    mol.SetProp("_Name", name)
    writer = Chem.SDWriter(f"../../data/3d_sdfs/{name}_3d.sdf")
    writer.write(mol)
    writer.close()
    print(f"Saved 3D structure for {name}")
