# Das hier sind .mat Dateien

from scipy.io import loadmat
import sklearn as sk
import os
import numpy as np

# Einlesen der Datensätze in den Ordnern in denen sie runtergeladen werden, für weitere Verarbeitung
# Die Variable base_path muss angepasst werden, je nachdem wo sie auf dem Computer gespeichert sind.

base_path = r"C:\\Users\\jana\\Documents\Bachelorarbeit\A Datenset\\Nasrabadi"

ADHD_part1 = os.path.join(base_path, "ADHD_part1")
ADHD_part2 = os.path.join(base_path, "ADHD_part2")
Control_part1 = os.path.join(base_path, "Control_part1")
Control_part2 = os.path.join(base_path, "Control_part2")

data = np.array([])
target = np.array([])

# Quelle: https://www.geeksforgeeks.org/python/python-loop-through-folders-and-files-in-directory/
count = 0
for file in os.scandir(ADHD_part1):
    if file.is_file():
        with open(file.path, 'rb') as f:
            count += 1
            mat_data = loadmat(f)
            file_index = file.name[0:-4] # Festlegung des Indexes, unter dessen Key die Daten in den jeweiligen Dateien gespeichert sind
            print(count)
            data = np.append(data, mat_data[file_index])
            print(file_index, mat_data[file_index].shape, data.shape)
            target = np.append(target, 1) # ADHD label

# Funktioniert so noch ned, die 19 Spalten werden nicht gespiegelt und es wird nicht klar ersichtlich welche Datensätze wo dazu gehören, idk how to fix that yet but I will fix it
print(data.shape)
print(target.shape)