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


# Konkrete Dateneinträge zum testen und rumprobieren
represantative_adhd_record = loadmat(os.path.join(ADHD_part1, "v1p.mat"))
represantative_control_record = loadmat(os.path.join(Control_part1, "v42p.mat"))


# Data Strukturen wie bei sckit-learn Datensätzen, um die Daten zu speichern und weiterzuverarbeiten
data = np.array([])
target = np.array([])


# Dictionary zum Sammeln der allgemeinen Daten, um sich einen Überblick über die Stichproben zu verschaffen
data_info = {}
identifier_count = 0

# Auslesen der Dateien direkt aus dem Ordner, in dem sie gespeichert sind
# Quelle: https://www.geeksforgeeks.org/python/python-loop-through-folders-and-files-in-directory/

def extract_data_from_folder(folder: str):
    global identifier_count
    for file in os.scandir(folder):
        if file.is_file():
            with open(file.path, 'rb') as f:
                print(identifier_count)
                identifier_count += 1
                current_mat_data = loadmat(f)
                current_file_index = file.name[0:-4] # Festlegung des Indexes, unter dessen Key die Daten in den jeweiligen Dateien gespeichert sind
                if(folder.startswith("ADHD")):
                    data_info[identifier_count] = dict(file_index=current_file_index, data=current_mat_data[current_file_index], shape=current_mat_data[current_file_index].shape, Diagnosed=1) # 1 for yes, does have ADHD
                else: # Control Group
                    data_info[identifier_count] = dict(file_index=current_file_index, data=current_mat_data[current_file_index], shape=current_mat_data[current_file_index].shape, Diagnosed=0) # 0 for no, does not have ADHD



def main():
    #show_record_info(represantative_adhd_record)
    #show_record_info(represantative_control_record)
    extract_data_from_folder(ADHD_part1)
    extract_data_from_folder(ADHD_part2)
    extract_data_from_folder(Control_part1)
    extract_data_from_folder(Control_part2)
    print(data_info)
    print(data_info.keys())

# Funktion zum Anzeigen von Informationen über die geladenen Datensätze
def show_record_info(record):
    print(f"Record Type: {type(record)}")
    print(f"Record Keys: {record.keys()}")
    for key in record.keys():
        print(f"Key: {key}, Content Type: {type(record[key])}")
        if key.startswith('v'):
            print(f"data shape: {record[key].shape}")
            continue

main()

# Testing Space für temporäre print-Befehle zum Checken
#print(represantative_adhd_record['v1p'])