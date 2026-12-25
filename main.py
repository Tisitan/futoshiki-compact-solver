import glob

def solve(rows):
  for input, i, j, line, start in rows[len(rows[1]) + 1:]:
    if (rows[i][j]> rows[line][start]) == input and rows[i][j] * rows[line][start]:
      return
  for line in range(1, len(rows[1])):
    for start in range(1, len(rows[1])):
      if not rows[line][start]:
        for input in range(1, len(rows[1])):
          if input not in rows[line] + [rows[line][start] for line in range(1, len(rows[1]))]:
            rows[line][start] = input
            solve(rows)
        rows[line][start] = 0
        return
  for line in range(1, len(rows[1])):
    for start in range(1, len(rows[1])):
      print(rows[line][start], file = open(glob.glob('/input/*')[0].replace('in','out'),'a'))
  exit()
solve([['<'in line] + [int(token) for token in line.split() if token <'<'] for line in open(glob.glob('/input/*')[0])])