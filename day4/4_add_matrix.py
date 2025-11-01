X = [[1,2,3],
     [4,5,6],
     [7,8,9]]
Y = [[9,8,7],
     [6,5,4],
     [3,2,1]]

Z = [[X[i][j]+Y[i][j] for j in range(3)] for i in range (3)]
print("矩阵加法结果：")
for row in Z:
    print (row)