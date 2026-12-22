def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    c = []

    if len(a[0]) != len(b):
        return -1

    for i in range(len(a)):
        c.append([])
        
        for j in range(len(b[0])):
            
            c[i].append(sum(a[i][k] * b[k][j] for k in range(len(a[0]))))

    return c