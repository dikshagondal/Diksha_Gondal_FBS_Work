#1. ()
tu = (10, 20, 30, 'a', 3.14)
#tu = (10,) # use comma for single value

#2. Heterogenous

#3. ordered

#4. Immutable
#5. Duplicate elements are allowed
#tu[0] =50 #raise eror
import sys
li = []
tu = ()
print(sys.getsizeof(li))
print(sys.getsizeof(tu))
print(type(tu))
print(tu)