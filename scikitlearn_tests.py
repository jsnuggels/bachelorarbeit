import sklearn as sk

test_data = sk.datasets.load_iris()

print("Daten zu data:")
print(test_data.data)
print(test_data.data.shape)
print(type(test_data.data))

print("Daten zu target:")
print(test_data.target)
print(test_data.target.shape)
print(type(test_data.target))