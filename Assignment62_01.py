import numpy as np

image = np.array([
    [0,0,0,0,0],
    [0,0,0,0,0],
    [1,1,1,1,1],
    [0,0,0,0,0],
    [0,0,0,0,0]
])

kernel = np.array([
    [-1,-1,-1],
    [ 0, 0, 0],
    [ 1, 1, 1]
])

feature_map = np.zeros((3,3))

for i in range(3):
    for j in range(3):
        region = image[i:i+3, j:j+3]
        
        print(f"\nRegion at position ({i},{j}):")
        print(region)
        
        result = np.sum(region * kernel)
        
        print("Calculation:", (region * kernel).flatten())
        print("Output:", result)
        
        feature_map[i][j] = result

print("\nFinal Feature Map:")
print(feature_map)