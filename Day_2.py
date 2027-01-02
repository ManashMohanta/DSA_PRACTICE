# Function to check whether the list contains duplicate elements
def containsDuplicate(nums):

    # Find the total number of elements in the original list
    original_length = len(nums)

    # Convert the list into a set (set removes duplicate elements)
    unique_length = len(set(nums))

    # Compare original list length with unique elements length
    if original_length != unique_length:

        # If lengths are different, duplicate elements exist
        return True

    # If lengths are equal, all elements are unique
    return False


# Input list
nums = [1, 2, 3, 1]

# Call the function and store the result
result = containsDuplicate(nums)

# Print the final result
print(result)