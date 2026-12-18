set1={10,20,30,40}
set2={30,40,50,60}
set1.add(70)
set1.update([80,90])
print("update ",set1)

set2.discard(100)
print("discard ",set2)

c=set1.remove(20)
print("remove :",set1)

set1.copy()
set1.pop()
print("pop :",set1)

print("union",set1|set2)
print("intersection",set1&set2)
print("difference",set1-set2)
print("symmentric difference",set1^set2)
print("subset ",set1.issubset(set2))
print("superset ",set2.issuperset(set1))
print("disjoint ",set1.isdisjoint(set2))
print("length of set1 :",len(set1))
print("backup ",set1.copy())