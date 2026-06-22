import streamlit as st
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

        pos = low + ((key - arr[low]) * (high - low)) // (arr[high] - arr[low])

        if arr[pos] == key:
            end_time = time.perf_counter()
            return pos, probes, end_time - start_time

        elif arr[pos] < key:
            low = pos + 1
        else:
            high = pos - 1

    end_time = time.perf_counter()
    return -1, probes, end_time - start_time


st.title("Interpolation Search Analysis")

dataset_type = st.selectbox(
    "Select Dataset Type",
    ["Uniform", "Non-Uniform"]
)

size = st.number_input(
    "Dataset Size",
    min_value=10,
    max_value=100000,
    value=1000
)

if st.button("Generate Dataset"):

    if dataset_type == "Uniform":
        arr = sorted(random.sample(range(1, size * 20), size))
    else:
        arr = sorted([i * i for i in range(1, size + 1)])

    st.session_state["arr"] = arr

    st.success("Dataset Generated Successfully!")

if "arr" in st.session_state:

    st.write("First 20 Elements:")
    st.write(st.session_state["arr"][:20])

    key = st.number_input("Enter Search Key", value=1)

    if st.button("Search"):

        index, probes, exec_time = interpolation_search(
            st.session_state["arr"],
            key
        )

        if index != -1:
            st.success(f"Key Found at Index {index}")
        else:
            st.error("Key Not Found")

        st.write("Number of Probes:", probes)
        st.write("Execution Time:", exec_time, "seconds")