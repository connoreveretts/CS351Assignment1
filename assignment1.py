import time
import random
import statistics
import matplotlib.pyplot as plt

random.seed(113)

# Selection Sort Algorithm
def selection_sort(arr):
    arr = arr.copy()  
    n = len(arr)
    # Ilterate through array
    for i in range(n):
        min_idx = i
        # Find the minimum element in array
        for j in range(i+1, n):
            # Compare values and swap if needed
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    # Return sorted array
    return arr

# Merge Sort Algorithm
def merge_sort(arr):
    # Ilterate through array
    if len(arr) <= 1:
        return arr.copy()
    # Divide array into halves
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    # Return sorted halves
    return merge(left, right)

#  Function to merge two sorted arrays
def merge(left, right):
    result = []
    i = j = 0
    # Compare elements from both of the arrays and then merge
    while i < len(left) and j < len(right):
        # Compare and merge
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        # If right element is smaller
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    # Return sorted array
    return result

# Bubble Sort Algorithm (Extra Credit)
def bubble_sort(arr):
    arr = arr.copy()
    n = len(arr)
    # Iterate through array
    for i in range(n):
        swapped = False
        # For each element, compare with next and float the largest up
        for j in range(0, n - i - 1):
            # Compare and swap if needed
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        # If no two elements were swapped, the array is done
        if not swapped:
            break
    # Return Sorted array
    return arr

# Function to time the algorithms
def time_algorithm(algo, arr):
    start = time.perf_counter()
    algo(arr)
    end = time.perf_counter()
    return end - start

# Generate the random test data
def generate_test_data(n):
    return [random.randint(1, 1000) for _ in range(n)]

# Main function to run the test
def run_experiment():
    # The input sizes
    sizes = [100, 500, 1000, 5000]
    # The algorithms
    algorithms = {'SelectionSort': selection_sort, 'MergeSort': merge_sort, 'BubbleSort': bubble_sort}
    
    results = {}
    # Run the tests
    for n in sizes:
        # For each algorithm
        for algo_name, algo_func in algorithms.items():
            # Warm-up
            algo_func(generate_test_data(n))
            # 5 trials total
            times = [time_algorithm(algo_func, generate_test_data(n)) for _ in range(5)]
            results[(n, algo_name)] = statistics.median(times)
    
    # Results table
    print("Input Size      SelectionSort    MergeSort      BubbleSort")
    print("-" * 60)
    # Printing in a formatted table
    for n in sizes:
        sel = results[(n, 'SelectionSort')]
        merge = results[(n,  'MergeSort')]
        bubble = results[(n, 'BubbleSort')]
        print(f"{n:<15} {sel:<15.6f} {merge:<15.6f} {bubble:<15.6f}")
    
    # Create plots
    selection_times = [results[(n, 'SelectionSort')] for n in sizes]
    merge_times = [results[(n, 'MergeSort')] for n in sizes]
    bubble_times = [results[(n, 'BubbleSort')] for n in sizes]
    
    plt.figure(figsize=(12, 5))
    
    # Linear plot
    plt.subplot(1, 2, 1)
    plt.plot(sizes, selection_times, 'ro-', label='SelectionSort')
    plt.plot(sizes, merge_times, 'bs-', label='MergeSort')
    plt.plot(sizes, bubble_times, 'g^-', label='BubbleSort')
    plt.xlabel('Input Size (n)')
    plt.ylabel('Median Time (seconds)')
    plt.title('Algorithm Performance - Linear Scale')
    plt.legend()
    plt.grid(True)
    
    # Log-log plot
    plt.subplot(1, 2, 2)
    plt.loglog(sizes, selection_times, 'ro-', label='SelectionSort')
    plt.loglog(sizes, merge_times, 'bs-', label='MergeSort')
    plt.loglog(sizes, bubble_times, 'g^-',  label='BubbleSort')
    plt.xlabel('Input Size (n) - Log Scale')
    plt.ylabel('Median Time (seconds) - Log Scale')
    plt.title('Algorithm Performance - Log Scale')
    plt.legend()
    plt.grid(True)
    plt.show()
    return results

if __name__ == "__main__":
    run_experiment()