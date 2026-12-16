import torch
import numpy

print(torch.__version__)

scalar = torch.tensor(5)

vector = torch.tensor([1, 5, 6])

matrix1 = torch.tensor([
    [1, 2, 3],
    [4, 5, 6]
    ])

matrix2 = torch.tensor([
    [1, 5, 8],
    [2, 4, 3]
])

tensor_3d = torch.tensor([
    [
        [1, 2, 3],
        [4, 5, 6]
    ],
    [
        [7, 8, 9],
        [10, 11, 12]
    ]
])

x = torch.tensor([
    [[1, 2, 3], [4, 5, 6]],
    [[7, 8, 9], [10, 11, 12]],
    [[13, 14, 15], [16, 17, 18]]
])

# Below is used when adding matrices together, this does not change the shape of the 
# matrix but instead adds the values together 
resultingMatrix = matrix1 + matrix2

#Below is used when combining 2 matrices into a 3d tensor, just adding them together
#results in a 2d tensor still  
result = torch.stack([matrix1,matrix2])

print(matrix1.ndim)
print(matrix1.shape)
print(matrix1.dtype)
print(matrix1.numel())
print(resultingMatrix)
print(result)
print(result.shape)
print(tensor_3d.shape)
print(tensor_3d.numel)
#in order to find the number 17, 4, the whole third matrix, the entire row containing
# [10, 11, 12], and the shape x[2, 1] would have:
print(x[2, 1, 1])
print(x[0, 1, 0])
print(x[2])
print(x[1, 1])
print(x[2, 1].shape)
