def read_from_file():
    with open('input.txt') as f:
        matrix = [list(map(int, line.split())) for line in f]
    return matrix

def build_fig(matrix, visited, start_x, start_y, cells):
    n = len(matrix)
    stack = [(start_x, start_y)]
    visited[start_x][start_y] = True

    while stack:
        x, y = stack.pop()
        cells.append((x, y))

        #up
        if x>0 and matrix[x-1][y]==1 and not visited[x-1][y]:
            visited[x-1][y] = True
            stack.append((x-1, y))
        # down
        if x < n-1 and matrix[x+1][y]==1 and not visited[x+1][y]:
            visited[x+1][y] = True
            stack.append((x+1, y))
        # left
        if y>0 and matrix[x][y-1]==1 and not visited[x][y-1]:
            visited[x][y-1] = True
            stack.append((x, y-1))
        # right
        if y < n-1 and matrix[x][y+1]==1 and not visited[x][y+1]:
            visited[x][y+1] = True
            stack.append((x, y+1))

def count_fig(matrix):
    n = len(matrix)
    visited = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(False)
        visited.append(row)
    
    squares = 0
    circles = 0

    for i in range(n):
        for j in range(n):
            if matrix[i][j]==1 and not visited[i][j]:
                cells = []
                build_fig(matrix, visited, i, j, cells)
                
                rows = []
                cols = []
                for cell in cells:
                    x = cell[0]
                    y = cell[1]
                    rows.append(x)
                    cols.append(y)
                
                h = max(rows)-min(rows)+1
                w = max(cols)-min(cols)+1
                if h==w and len(cells)==h*w:
                    squares += 1
                else: 
                    circles+=1
    return squares, circles
matrix = read_from_file()
s,c = count_fig(matrix)
print(s,c)
