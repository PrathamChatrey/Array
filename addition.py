# Function to add two one-dimensional arrays
def add_array(arr1, arr2):
    result = []

    for i in range(len(arr1)):
        result.append(arr1[i] + arr2[i])

    return result


# Input first array
arr1 = [10, 20, 30, 40, 50]

# Input second array
arr2 = [5, 10, 15, 20, 25]

# Calling function
sum_array = add_array(arr1, arr2)

# Display arrays
print("First Array:", arr1)
print("Second Array:", arr2)
print("Addition of Two Arrays:", sum_array)
