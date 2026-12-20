set1 = {1, 2, 3, 4, 5, 6}
set2 = {4, 5, 6, 7, 8, 9}

not_common = sorted(set1.symmetric_difference(set2), reverse=True)
print(*not_common)  # Output: 9 8 7 3 2 1