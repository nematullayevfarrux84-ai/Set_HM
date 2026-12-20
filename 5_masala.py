soz1 = input("1-so'zni kiriting: ")
soz2 = input("2-so'zni kiriting: ")


is_anagram = len(soz1) == len(soz2) and set(soz1) == set(soz2)
print(is_anagram)