s1 = frozenset({10, 20, 30})
s2 = frozenset({20, 30, 40})

# 1. union()
print("union:", s1.union(s2))

# 2. intersection()
print("intersection:", s1.intersection(s2))

# 3. difference()
print("difference:", s1.difference(s2))

# 4. symmetric_difference()
print("symmetric difference:", s1.symmetric_difference(s2))

# 5. issubset()
print("subset:", frozenset({20}).issubset(s2))

# 6. issuperset()
print("superset:", s2.issuperset(frozenset({20})))

# 7. isdisjoint()
print("disjoint:", s1.isdisjoint(frozenset({50, 60})))

# 8. copy()
s3 = s1.copy()
print("copy:", s3)