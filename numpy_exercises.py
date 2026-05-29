import numpy as np

print("=== Array Creation and Data Types ===")
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print("arr:", arr)
print("dtype:", arr.dtype)

arr_float = np.array([1, 2, 3], dtype=np.float32)
print("arr_float:", arr_float)
print("dtype:", arr_float.dtype)

print("\n=== Indexing and Slicing ===")
print("first element:", arr[0])
print("last element:", arr[-1])
print("slice 2:5:", arr[2:5])
print("every second element:", arr[::2])

print("\n=== Copy vs View ===")
view_arr = arr[2:6]
copy_arr = arr[2:6].copy()
view_arr[0] = 99
copy_arr[1] = 88
print("after modifying view_arr:", arr)
print("copy_arr (unchanged original):", copy_arr)

print("\n=== Join and Split ===")
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
joined = np.concatenate([arr1, arr2])
print("concatenate:", joined)

print("\n=== Reshape and Transpose ===")
mat = np.arange(1, 13).reshape(3, 4)
print("mat:\n", mat)
print("transpose:\n", mat.T)

print("\n=== Mathematical Operations ===")
print("arr + 5:", arr + 5)
print("arr * 2:", arr * 2)
print("arr squared:", arr ** 2)

print("\n=== Statistical Operations ===")
print("sum:", np.sum(arr))
print("mean:", np.mean(arr))
print("median:", np.median(arr))
print("standard deviation:", np.std(arr))
print("minimum:", np.min(arr), "maximum:", np.max(arr))

print("\n=== Random Number Generation ===")
np.random.seed(42)
random_gauss = np.random.normal(loc=0.0, scale=1.0, size=(3, 3))
random_ints = np.random.randint(0, 10, size=5)
print("random normal:\n", random_gauss)
print("random ints:", random_ints)

print("\n=== Sorting and Searching ===")
unsorted = np.array([7, 2, 5, 1, 9])
print("unsorted:", unsorted)
print("sorted:", np.sort(unsorted))
print("argsort:", np.argsort(unsorted))
print("searchsorted (insert 6):", np.searchsorted(np.sort(unsorted), 6))

print("\n=== Masking and Filtering ===")
mask = arr % 2 == 0
print("even mask:", mask)
print("even values:", arr[mask])
print("values > 5:", arr[arr > 5])

print("\n=== Unique Elements and Set Operations ===")
vals = np.array([1, 2, 2, 3, 4, 4, 5])
print("unique:", np.unique(vals))
print("union:", np.union1d(arr1, arr2))
print("intersection:", np.intersect1d(vals, arr))
print("set difference (vals - arr1):", np.setdiff1d(vals, arr1))



