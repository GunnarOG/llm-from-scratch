import torch
import numpy as np

v = torch.tensor([10, 20, 30, 40, 50, 60])

#slicing, which is accessing many elements and not just one using indexing 
# v[start:stop:step] begin:end:how many positions each time end is excluded

v[0:4:1]

#indexing and slicing below, the shape is different because when indexing a dimension
# is removed whereas in slicing the dimension and thefore shape stays the same
v[0]
v[0:1]

d = torch.tensor([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10 ,11, 12]
])

print(d[0:2, 1:3])


m = torch.tensor([
    [10, 20, 30, 40, 50],
    [60, 70, 80, 90, 100],
    [110, 120, 130, 140, 150],
    [160, 170, 180, 190, 200]
])

#Print the entire second row.
#Print the entire third column.
#Print the first two rows.
#Print the last two columns.
#Extract the numbers [[70, 80], [120, 130]] as a matrix.
#Print every second column.
#Print the last row while preserving its two dimensions.
#Print the shape, ndim and numel of the result from requirement 7.
print(m[1,:])
print(m[:,2])
print(m[0:2,:])
print(m[:,-2:])
print(m[1:3,1:3])
print(m[:,::2])
print(m[-1:,:])