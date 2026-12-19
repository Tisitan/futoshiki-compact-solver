import os
for source in os.listdir(os.environ.get('MAKEFUN_INPUT_DIR', '/input')):
  rows = [[int(n) if n < '<' else n == '<' for n in line.split()] for line in open(os.environ.get('MAKEFUN_INPUT_DIR', '/input') + '/' + source)]
  def solve(rows):
    for r, d, n, i, j in rows[rows[0][0]+2:]:
      if n == (rows[i][j-1] < rows[r][d-1]) and rows[r][d-1] * rows[i][j-1]:
        return
    for row in rows[1:rows[0][0]+1]:
      for j in range(1, rows[0][0]+1):
        if not row[j-1]:
          for n in range(1, rows[0][0]+1):
            if n not in row+[row[j-1] for row in rows[1:rows[0][0]+1]]:
              row[j-1] = n
              solve(rows)
          row[j-1] = 0
          return
    print(*sum(rows[1:rows[0][0]+1], []), file = open(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output') + '/' + source[:-2]+'out', 'w'))
    exit()
  solve(rows)