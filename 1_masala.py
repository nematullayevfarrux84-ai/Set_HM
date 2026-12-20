set1 = {1, 2, 3, 4, 5, 6}
set2 = {4, 5, 6, 7, 8, 9}

common_sum = sum(set1.intersection(set2))
only_first_sum = sum(set1.difference(set2))

result = common_sum - only_first_sum
print(result)  # Output: 9