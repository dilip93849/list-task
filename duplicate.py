dup_list = [1, 2, 2, 3, 3, 4]
duplicates = list(set([x for x in dup_list if dup_list.count(x) > 1]))
print("Duplicates:", duplicates
