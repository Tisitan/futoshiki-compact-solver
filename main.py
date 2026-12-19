import os

def solve(rows = [[0] + [int(n) if n < '<' else n == '<' for n in line.split()] for line in open(os.environ.get("MAKEFUN_INPUT_DIR", '/input') + '/' + os.listdir(os.environ.get("MAKEFUN_INPUT_DIR", '/input'))[0])]):
  for n, i, j, n, key, value in rows[len(rows[1]) + 1:]:
    if n == (rows[key][value]<rows[i][j]) and rows[i][j] and rows[key][value]:
      return
  for key in range(1, len(rows[1])):
    for value in range(1, len(rows[1])):
      if not rows[key][value]:
        for n in range(1, len(rows[1])):
          if n not in rows[key] + [rows[key][value] for key in range(1, len(rows[1]))]:
            rows[key][value] = n
            solve(rows)
        rows[key][value] = 0
        return
  for key in range(1, len(rows[1])):
    for value in range(1, len(rows[1])):
      print(rows[key][value], file = open(os.environ.get("MAKEFUN_OUTPUT_DIR", '/output') + '/' + os.listdir(os.environ.get("MAKEFUN_INPUT_DIR", '/input'))[0][:-2] + 'out', 'a'))
  exit()
solve()