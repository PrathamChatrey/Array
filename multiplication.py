# Function to multiply two one-dimensional arrays
def multiply_array(arr1, arr2):
    result = []

    for i in range(len(arr1)):
        result.append(arr1[i] * arr2[i])

    return result


# First array
arr1 = [2, 4, 6, 8, 10]

# Second array
arr2 = [5, 3, 2, 4, 6]

# Calling function
mul_array = multiply_array(arr1, arr2)

# Display arrays
print("First Array:", arr1)
print("Second Array:", arr2)
print("Multiplication of Two Arrays:", mul_array)
