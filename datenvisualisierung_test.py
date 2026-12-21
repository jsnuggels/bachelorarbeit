# Quelle: Thoughtful Machine Learning with Python, Mathew Kirk, ISBN: 978-1-491-92413-6, S. 80

import pandas as pd
import json
import matplotlib.pyplot as plt

# Pfad zur CSV-Datei
csv_file_path = "C:\\Users\\jana\\Documents\\Bachelorarbeit\\A Datenset\\BALLADEER ADHD DATASET\\UB0004\\SlacklineLvl1\\1686231664\\UB0004_EEG_CGX_2023_06_08T15.35.53.csv"

übersicht = json.load(open("C:\\Users\\jana\\Documents\\Bachelorarbeit\\A Datenset\\BALLADEER ADHD DATASET\\users_demographics.json"))
diagnosed_counter = 0
not_diagnosed_counter = 0
undetermined_diagnosed_counter = 0

gruppe_1 = {}
gruppe_2 = {}
for user in übersicht:
    if user["group"] == 1:
        gruppe_1[user["user"]] = user
    elif user["group"] == 2:
        gruppe_2[user["user"]] = user

print(f"Gruppe 1: {len(gruppe_1)}")
print(f"Gruppe 2: {len(gruppe_2)}")

for user in gruppe_2.values():
    if user["diagnosed"] == "yes":
        diagnosed_counter += 1
    elif user["diagnosed"] == "no":
        not_diagnosed_counter += 1
    else:
        undetermined_diagnosed_counter += 1

print(f"Diagnosed: {diagnosed_counter}")
print(f"Not Diagnosed: {not_diagnosed_counter}")
print(f"Undetermined: {undetermined_diagnosed_counter}")
# Daten einlesen
data_frame = pd.read_csv(csv_file_path)
xpoints = data_frame['timestamps'].values
for data in data_frame.columns[1:3]:  # Überspringt die erste Spalte (timestamps)
    ypoints = data_frame[data].values
    plt.subplot(2, 2, 1)
    plt.plot(xpoints, ypoints, label=data)
for data in data_frame.columns[1:4]:  # Überspringt die ersten drei Spalten (timestamps, data1, data2)
    ypoints = data_frame[data].values
    plt.subplot(2, 2, 2)
    plt.plot(xpoints, ypoints, label=data)
plt.legend()
plt.show()

formatierte_daten = data_frame.head()  # Zeigt die ersten fünf Zeilen des DataFrames an
print(data_frame.head())  # Zeigt die ersten fünf Zeilen des DataFrames an