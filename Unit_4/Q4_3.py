# Name:Nitish Kumar Rajak
# ERP ID: RU-25-10914
# Unit: 4
# Question: 4.3

import numpy as np

rng = np.random.default_rng(42)

arr = rng.integers(50, 201, 120)
matrix = arr.reshape(30, 4)
weekly = matrix.reshape(3, 10, 4)

print("Matrix:\n", matrix)
print("Weekly shape:", weekly.shape)

print("Row sum:", matrix.sum(axis=1))
print("Column sum:", matrix.sum(axis=0))

print("Row mean:", matrix.mean(axis=1))
print("Column mean:", matrix.mean(axis=0))

print("Row std:", matrix.std(axis=1))
print("Column std:", matrix.std(axis=0))

print("Row argmax:", matrix.argmax(axis=1))
print("Column argmax:", matrix.argmax(axis=0))

print("First week:", matrix[:7])
print("First store:", matrix[:, 0])

limit = np.percentile(matrix, 90)
print("Above 90th percentile:", matrix[matrix > limit])

shares = matrix / matrix.sum(axis=1, keepdims=True) * 100
print("Percentage shares:", shares)

data = matrix.astype(float)
data[0, 0] = np.nan

masked = np.ma.masked_invalid(data)

for col in range(data.shape[1]):
    data[np.isnan(data[:, col]), col] = np.ma.median(masked[:, col])

print("Clean matrix:", data)