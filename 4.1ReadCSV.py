
import pypsa 
import pandas as pd
import numpy as np

# Table=pd.read_csv("renewable_energy_data.csv")
# print(Table)
grid=pypsa.Network(name="Grid")
csv_folder="CSV_Folder"
grid.import_from_csv_folder(csv_folder)
# Run Load Flow
grid.pf()
grid.lpf()
