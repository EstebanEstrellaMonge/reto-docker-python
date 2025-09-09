def LongestConsecutive (arr):
    nums = set(arr)
    longest = 0
    for num in nums:
        if num - 1 not in nums:  # inicio de una secuencia
            length = 1
            while num + length in nums:
                length += 1
            longest = max(longest, length)
    return longest

# Ejemplos
print(LongestConsecutive ([6, 7, 3, 1, 100, 102, 6, 12])) #2
print (LongestConsecutive ([5, 6, 1, 2, 8, 9, 7])) #5
print (LongestConsecutive ([1,2,3,4])) #4