# the define the set
A={1,2,3,4,5}
print(A)
# adding the element to set
A.add(6)
print(A)
# removing the element from set
A.remove(3)
print(A)
# iterating through the set
for a in A:
    print(a)
# checking the element in set
print(4 in A)
num = 10
if num in A:
    print(f"{num} is present in the set A")
else:
    print(f"{num} is not present in the set A")
# set operations
B={4,5,6,7,8}
# union
C=A.union(B)
print("Union of A and B:",C)
# intersection
D=A.intersection(B)
print("Intersection of A and B:",D)
# difference
E=A.difference(B)
print("Difference of A and B (A-B):",E)
#is the duplicate element allowed in set
F={1,2,2,3,4,4,5}
print(F)
# length of the set
print("Length of set A:",len(A))
# clearing the set
A.clear()
print("Set A after clearing:",A)
# copying the set
G=B.copy()
print("Copy of set B:",G)
