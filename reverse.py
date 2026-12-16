# without using built in function
def reverse_without_builtin(arr):
  left = 0
  right = len(arr) - 1

  while left < right:
    arr[left], arr[right] = arr[right], arr[left]
    left += 1
    right -= 1

  return arr

numbers = [10, 20, 30, 40, 50]
print("Reversed (no built-in):", reverse_without_builtin(numbers.copy()))


# with using built in function
numbers = [10, 20, 30, 40, 50]

# Option A: Using reversed() built-in function (returns a new reversed iterator)
reversed_list = list(reversed(numbers))
print("Using reversed():", reversed_list)

# Option B: Using list.reverse() built-in method (reverses in-place, returns None)
in_place_list = numbers.copy()
in_place_list.reverse()
print("Using .reverse():", in_place_list)

# Option C: Slice notation (idiomatic Python shorthand, creates a new list)
sliced_list = numbers[::-1]
print("Using slicing [::-1]:", sliced_list)
