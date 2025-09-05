
original_matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]

def transpose_matrix(matrix):
    num_rows = len(matrix)
    num_cols = len(matrix[0])

    transposed = []
    for i in range(num_cols):
        t_r = []
        for j in range(num_rows):
            t_r.append(matrix[j][i])
        transposed.append(t_r)
    return transposed


transposed_matrix = transpose_matrix(original_matrix)
for row in transposed_matrix:
    print(row)
