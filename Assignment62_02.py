import numpy as np

feature_map = np.array([
    [3, 3, 3],
    [0, 0, 0],
    [-3, -3, -3]
])

print("Original Feature Map:\n", feature_map)

relu_output = np.maximum(0, feature_map)
print("\nReLU Output:\n", relu_output)

pool_size = 2
stride = 1

rows, cols = relu_output.shape
pooled_output = []

for i in range(rows - pool_size + 1):
    row = []
    for j in range(cols - pool_size + 1):
        region = relu_output[i:i+pool_size, j:j+pool_size]
        max_val = np.max(region)
        
        print(f"\nRegion ({i},{j}):\n", region)
        print("Max Value:", max_val)
        
        row.append(max_val)
    pooled_output.append(row)

pooled_output = np.array(pooled_output)

print("\nMax Pooling Output:\n", pooled_output)