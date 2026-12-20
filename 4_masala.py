ali = {"Toshkent", "Samarqand", "Buxoro", "Andijon"}
vali = {"Toshkent", "Farg'ona", "Buxoro", "Xiva"}

both = ali.intersection(vali)
only_ali = ali.difference(vali)

print("Ikkalasi ham borgan:", both)         # {'Toshkent', 'Buxoro'}
print("Faqat Ali borgan:", only_ali)        # {'Samarqand', 'Andijon'}