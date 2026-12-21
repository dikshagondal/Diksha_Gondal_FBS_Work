s1 = {10, 20, 30}
s2 = {20, 30, 40}

# 1. add()
s1.add(50)
print("add:", s1)

# 2. update()
s1.update([60, 70])
print("update:", s1)

# 3. remove()
s1.remove(70)
print("remove:", s1)

# 4. discard()
s1.discard(60)
print("discard:", s1)

# 5. pop()
s1.pop()
print("pop:", s1)

# 6. copy()
s3 = s1.copy()
print("copy:", s3)

# 7. union()
print("union:", s1.union(s2))

# 8. intersection()
print("intersection:", s1.intersection(s2))

# 9. difference()
print("difference:", s1.difference(s2))

# 10. symmetric_difference()
print("symmetric difference:", s1.symmetric_difference(s2))

# 11. issubset()
print("subset:", {20}.issubset(s2))

# 12. issuperset()
print("superset:", s2.issuperset({20}))

# 13. isdisjoint()
print("disjoint:", s1.isdisjoint({100, 200}))

# 14. clear()
s3.clear()
print("clear:", s3)