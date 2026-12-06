import numpy as np

n = int(input().strip())
elements = list(map(int, input().strip().split()))[:n]
arr = np.array(elements)

print(f"Maximum: {np.max(arr)}")
print(f"Minimum: {np.min(arr)}")
print(f"Mean: {np.mean(arr):.2f}")
print(f"Odd-index elements: {arr[1::2].tolist()}")
print(f"Array after adding 5: {(arr + 5).tolist()}")
