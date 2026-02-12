import numpy as np
datatype=[("name","S15"),("class", int),("height",float)]
studentdetails=[("Bob",6,47.56),("Timmy",5,44.8),("James",7,67.67),("Paul",6,60.45)]
students=np.array(studentdetails,dtype=datatype)
print("Original Array:")
print(students)
print("Sorted by height:")
print(np.sort(students,order="height"))