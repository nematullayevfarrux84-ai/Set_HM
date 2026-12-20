set1 = {4, 5, 6, 7, 8, 9}
set2 = {5, 6, 7, 10, 11}

not_common_sum = sum(set1.symmetric_difference(set2))
common_sum = sum(set1.intersection(set2))

result = not_common_sum - common_sum
print(result)  