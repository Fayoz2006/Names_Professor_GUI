import time

def linear_search(names, target):
    start_time = time.time()
    for i, name in enumerate(names):
        print(f"Linear search checking index {i}: {name}")
        if name == target:
            end_time = time.time()
            return True, end_time - start_time
    end_time = time.time()
    return False, end_time - start_time

def binary_search(names, target):
    sorted_names = sorted(names)
    start_time = time.time()
    left, right = 0, len(sorted_names) - 1
    while left <= right:
        mid = (left + right) // 2
        print(f"Binary search checking mid {mid}: {sorted_names[mid]}, left={left}, right={right}")
        if sorted_names[mid] == target:
            end_time = time.time()
            return True, end_time - start_time
        elif sorted_names[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    end_time = time.time()
    return False, end_time - start_time