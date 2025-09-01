from operator import truediv
import sys
import math

if len(sys.argv) < 2:
    print('Usage for part 1: python hw2.py p1_test*.txt')
    print('Usage for part 2: python hw2.py p1_test*.txt [Removed Router Number]')
    sys.exit()

inFileName = sys.argv[1].split('.')[0]

# read the input file
inFile = open(f'./testcase/{sys.argv[1]}', 'r')
size = int(inFile.readline())
inTable = [ [-1]*size for i in range(size)]

for i in range(size):
    j = 0
    line = inFile.readline().split(' ')
    for num in line:
        if len(num.split('/')) != 1:
            num = num.split('/')[0]
        inTable[i][j] = int(num)
        j = j + 1
inFile.close()

# construct graph table
graph = [ [0]*size for i in range(size)]
for i in range(size):
    for j in range(size):
        if inTable[i][j] != -1:
            graph[i][j] = 1

if len(sys.argv) == 3:
    outFile = open(f'./testcase/{inFileName}_RmRouter{sys.argv[2]}.txt', 'w')
else:
    outFile = open(f'./testcase/{inFileName}_GenTable.txt', 'w')

# find shortest path for all source
for i in range(size):
    if len(sys.argv) == 3 and i == int(sys.argv[2]) - 1:
        continue
    # initialize dis [[value], [from which node]]
    dis = [ [math.inf]*size for j in range(2)]
    for j in range(size):
        dis[1][j] = -1
    dis[0][i] = 0
    dis[1][i] = i

    setArr = [0]*size
    for j in range(size):
        setArr[j] = j
    
    # dijkstra
    while len(setArr) > 0:
        # find smallest node
        minNum = math.inf
        u = -1
        for m in setArr:
            if dis[0][m] < minNum:
                minNum = dis[0][m]
                u = m
        setArr.remove(u)
        #relax
        for v in range(len(graph[u])):
            if graph[u][v] == 1:
                if dis[0][v] > dis[0][u] + inTable[u][v]:
                    dis[0][v] = dis[0][u] + inTable[u][v]
                    dis[1][v] = u
    
    # construct forwarding table
    forward = [0]*size
    for m in range(size):
        if len(sys.argv) == 3 and m == int(sys.argv[2]) - 1:
            dis[0][m] = -1
            forward[m] = -1
            continue
        if m == i:
            forward[m] = m + 1
        else:
            n = m
            if len(sys.argv) == 3:
                flag = False
                while dis[1][n] != i:
                    if dis[1][n] == int(sys.argv[2]) - 1:
                        forward[m] = -1
                        dis[0][m] = -1
                        flag = True
                        break
                    n = dis[1][n]
                if not flag:
                    forward[m] = n + 1
            else:
                while dis[1][n] != i:
                    n = dis[1][n]
                forward[m] = n + 1
    dis[1] = forward

    # write the output file
    router = i + 1
    outFile.write(f'Routing table of router {router}:\n')
    for j in range(size):
        outFile.write(f'{dis[0][j]} {dis[1][j]}\n')
    outFile.flush()
outFile.close()