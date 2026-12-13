# Function to subtract two one-dimensional arrays
def subtract_array(arr1, arr2):
    result = []

    for i in range(len(arr1)):
        result.append(arr1[i] - arr2[i])

    return result


# First array
arr1 = [50, 40, 30, 20, 10]

# Second array
arr2 = [5, 10, 15, 5, 2]

# Calling function
sub_array = subtract_array(arr1, arr2)

# Display arrays
print("First Array:", arr1)
print("Second Array:", arr2)
print("Subtraction of Two Arrays:", sub_array)
