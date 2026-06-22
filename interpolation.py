import random
import time


def interpolation_search(arr, key):
    low = 0
    high = len(arr) - 1
    probes = 0

    start_time = time.perf_counter()

    while low <= high and key >= arr[low] and key <= arr[high]:

        probes += 1

        if low == high:
            end_time = time.perf_counter()
            if arr[low] == key:
                return low, probes, end_time - start_time
            return -1, probes, end_time - start_time

        if arr[high] == arr[low]:
            break

        pos = low + ((key - arr[low]) * (high - low)) // (
            arr[high] - arr[low]
        )

        if pos < low or pos > high:
            break

        if arr[pos] == key:
            end_time = time.perf_counter()
            return pos, probes, end_time - start_time

        elif arr[pos] < key:
            low = pos + 1

        else:
            high = pos - 1

    end_time = time.perf_counter()
    return -1, probes, end_time - start_time


print("\n===== INTERPOLATION SEARCH =====")

print("\nChoose Dataset Type")
print("1. Uniform Dataset")
print("2. Non-Uniform Dataset")

dataset_choice = int(input("Enter choice: "))

print("\nChoose Input Method")
print("1. Manual Entry")
print("2. Random Generation")

input_choice = int(input("Enter choice: "))

# MANUAL ENTRY
if input_choice == 1:
    arr = list(map(int, input("Enter sorted elements separated by space: ").split()))
    arr.sort()

# RANDOM GENERATION
else:
    size = int(input("Enter dataset size: "))

    if dataset_choice == 1:
        arr = sorted(random.sample(range(1, size * 20), size))

    else:
        arr = sorted([i * i for i in range(1, size + 1)])

print("\nDataset:")
print(arr)

key = int(input("\nEnter element to search: "))

index, probes, exec_time = interpolation_search(arr, key)

print("\n===== RESULT =====")

if index != -1:
    print("Key Found")
    print("Index Position:", index)
else:
    print("Key Not Found")

print("Number of Probes:", probes)
print("Execution Time:", exec_time, "seconds")