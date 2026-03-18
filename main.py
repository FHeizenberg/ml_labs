from sklearn.datasets import load_wine

data = load_wine()

X = data.data        # признаки
y = data.target      # классы
feature_names = data.feature_names
target_names = data.target_names

print(X.shape)       # (178, 13)
print(target_names)  # ['class_0', 'class_1', 'class_2']