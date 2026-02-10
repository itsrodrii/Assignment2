"""
Recursion Assignment Starter Code
Complete the recursive functions below to analyze the compromised file system.
"""

import os

# ============================================================================
# PART 1: RECURSION WARM-UPS
# ============================================================================

def sum_list(numbers):
    """
    Recursively calculate the sum of a list of numbers.
    """
    # Base case: empty list
    if len(numbers) == 0:
        return 0
    # Recursive case
    return numbers[0] + sum_list(numbers[1:])


def count_even(numbers):
    """
    Recursively count how many even numbers are in a list.
    """
    # Base case: empty list
    if len(numbers) == 0:
        return 0

    # Recursive case
    if numbers[0] % 2 == 0:
        return 1 + count_even(numbers[1:])
    else:
        return count_even(numbers[1:])


def find_strings_with(strings, target):
    """
    Recursively find all strings that contain a target substring.
    """
    # Base case: empty list
    if len(strings) == 0:
        return []

    # Recursive case
    rest_result = find_strings_with(strings[1:], target)

    if target in strings[0]:
        return [strings[0]] + rest_result
    else:
        return rest_result


# ============================================================================
# PART 2: COUNT ALL FILES
# ============================================================================

def count_files(directory_path):
    """
    Recursively count all files in a directory and its subdirectories.
    """
    count = 0
    items = os.listdir(directory_path)

    for item in items:
        item_path = os.path.join(directory_path, item)

        if os.path.isfile(item_path):
            count += 1
        elif os.path.isdir(item_path):
            count += count_files(item_path)

    return count


# ============================================================================
# PART 3: FIND INFECTED FILES
# ============================================================================

def find_infected_files(directory_path, extension=".encrypted"):
    """
    Recursively find all files with a specific extension in a directory tree.
    """
    infected_files = []
    items = os.listdir(directory_path)

    for item in items:
        item_path = os.path.join(directory_path, item)

        if os.path.isfile(item_path):
            if item_path.endswith(extension):
                infected_files.append(item_path)
        elif os.path.isdir(item_path):
            infected_files.extend(find_infected_files(item_path, extension))

    return infected_files


# ============================================================================
# TESTING & BENCHMARKING
# ============================================================================

if __name__ == "__main__":
    print("RECURSION ASSIGNMENT - STARTER CODE")
    print("Complete the functions above, then run this file to test your work.\n")

    ## 1. Uncomment to run tests for count_files functions
    print("Total files (Test Case 1):", count_files("test_cases/case1_flat")) # 5
    print("Total files (Test Case 2):", count_files("test_cases/case2_nested")) # 4
    print("Total files (Test Case 3):", count_files("test_cases/case3_infected")) # 5

    ## 2. Uncomment to run count_files for breached files
    print("Total files (breeched files):", count_files("breach_data")) # ???

    ## 3. Uncomment to run tests for find_infected_files function
    print("Total Infected Files (Test Case 1):", len(find_infected_files("test_cases/case1_flat"))) # 0
    print("Total Infected Files (Test Case 2):", len(find_infected_files("test_cases/case2_nested"))) # 0
    print("Total Infected Files (Test Case 3):", len(find_infected_files("test_cases/case3_infected"))) # 3

    ## 4. Uncomment to run find_infected breached files
    print("Total Infected Files (breached files):", len(find_infected_files("breach_data"))) # ???

    ## 5. Determine how many files were corrupted by department (Finance, HR, and Sales)

    #print("\n Uncomment the test functions in the main block to run tests!")
