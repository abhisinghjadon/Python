'''96. Generate all combinations and permutations of length from a list of elements using 𝑅 itertools.'''

from itertools import combinations, permutations

items = ['A', 'B', 'C']
r = 3

comb=combinations(items, r)
per=permutations(items,r)

comb_list = list(comb)
per_list = list(per)

print("Combination :", comb_list)
print("Combination (Distinct Pair) :", len(list(comb_list)))
print("Permutation :", per_list)
print("Permutation (Distinct Pair) :", len(list(per_list)))