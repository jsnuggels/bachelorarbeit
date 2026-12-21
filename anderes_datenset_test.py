# Das hier sind .mat Dateien

from scipy.io import loadmat
import sklearn as sk
import pandas as pd
import json
import numpy as np

v1p = loadmat(r"C:\Users\jana\Documents\Bachelorarbeit\A Datenset\Nasrabadi\ADHD_part1\v1p.mat")
v3p = loadmat(r"C:\Users\jana\Documents\Bachelorarbeit\A Datenset\Nasrabadi\ADHD_part1\v3p.mat")
v6p = loadmat(r"C:\Users\jana\Documents\Bachelorarbeit\A Datenset\Nasrabadi\ADHD_part1\v6p.mat")

def print_mat_info(mat_data, name):
    print(f"Information for {name}:")
    print(f"Keys: {mat_data.keys()}")
    print(f"Header: {mat_data['__header__']}")
    print(f"Version: {mat_data['__version__']}")
    print(f"Globals: {mat_data['__globals__']}")


print_mat_info(v1p, "v1p.mat")

# Write the complete matrix; str(v1p) abbreviates large NumPy arrays.
with open(r"test.txt", "w") as f:
    f.write(f"Information for v1p.mat:\n")
    f.write(f"Keys: {v1p.keys()}\n")
    f.write(f"Header: {v1p['__header__']}\n")
    f.write(f"Version: {v1p['__version__']}\n")
    f.write(f"Globals: {v1p['__globals__']}\n")
    f.write("v1p data:\n")
    np.savetxt(f, v1p["v1p"], fmt="%d")

# try with json instead
with open(r"test.json", "w") as json_file:
    json.dump({
        key: value.tolist() if isinstance(value, np.ndarray)
        else value.decode("utf-8") if isinstance(value, bytes)
        else value
        for key, value in v1p.items()
    }, json_file)

# Testumgebung für die EEG-Daten in v1p.mat
v1p_daten_raw = v1p['v1p'] # Daten in Form eines NumPy-Arrays/ndarray
v1p_daten_df = pd.DataFrame(v1p_daten_raw) # Daten in Form eines Pandas DataFrames
#print(v1p_daten_df.describe()) # statistische Zusammenfassung der Daten
#print(v1p_daten_df.isnull().sum()) # Überprüfung auf fehlende Werte