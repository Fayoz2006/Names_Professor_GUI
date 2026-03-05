import random
import time

def bubble_sort(names):
    arr = names.copy()
    n = len(arr)
    start_time = time.time()
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
        print(f"Bubble sort pass {i+1}: {arr}")
    end_time = time.time()
    return arr, end_time - start_time

def insertion_sort(names):
    arr = names.copy()
    start_time = time.time()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
        print(f"Insertion sort after {i} insertions: {arr}")
    end_time = time.time()
    return arr, end_time - start_time

def selection_sort(names):
    arr = names.copy()
    start_time = time.time()
    for i in range(len(arr)):
        min_idx = i
        for j in range(i+1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        print(f"Selection sort after {i+1} selections: {arr}")
    end_time = time.time()
    return arr, end_time - start_time

def merge_sort(names):
    arr = names.copy()
    start_time = time.time()
    def merge(left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    def sort(arr):
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left = sort(arr[:mid])
        right = sort(arr[mid:])
        merged = merge(left, right)
        print(f"Merge sort merge: {merged}")
        return merged

    sorted_arr = sort(arr)
    end_time = time.time()
    return sorted_arr, end_time - start_time

def bogo_sort(names):
    arr = names.copy()
    start_time = time.time()
    attempts = 0
    while not is_sorted(arr):
        random.shuffle(arr)
        attempts += 1
        print(f"Bogo sort attempt {attempts}: {arr}")
    end_time = time.time()
    return arr, end_time - start_time

def is_sorted(arr):
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False
    return True