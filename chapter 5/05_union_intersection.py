s1 = {0, 1, 2, 3, 56, 83, "Umair"}
s2 = {3, 1, 2, "Umair"}
print(s1, type(s1))
print(s2, type(s2))

union_set = s1.union(s2)
intersection_set = s1.intersection(s2)
subset = (s2.issubset(s1))
print("\n")
print("union_set: ", union_set, type(union_set))
print ("\n")
print("intersection_set: ", intersection_set, type(intersection_set))

print(subset)