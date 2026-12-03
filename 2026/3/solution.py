
def solution1(map):
    print(map)

    squares = 0
    cols, rows = len(map[0]), len(map)
    for col in range(cols):
        for row in range(rows):
            if map[row][col] == "#":
                # potential left-upper corner of a square
                max_square_size = min(cols-col, rows-row)
                for i in range(1, max_square_size):
                    if map[row][col + i] == "#" and map[row+i][col] == "#" and map[row+i][col+i] == "#":
                        squares += 1
    return squares


class Solution2:
    def __init__(self, map):
        self.map = map
        self.cols, self.rows = len(map[0]), len(map)

    def safe_has(self, x, y):
        return x >= 0 and y >= 0 and x < self.cols and y < self.rows and self.map[x][y] == "#"

    def solution(self):
        print(self.map)

        squares = 0

        for row in range(self.rows):
            for col in range(self.cols):

                if self.safe_has(row, col):
                    for next_row in range(row, self.rows):
                        for next_col in range(col+1, self.cols):

                            if self.safe_has(next_row, next_col):
                                diff_row = next_row - row
                                diff_col = next_col - col
                                if self.safe_has(row + diff_col, col-diff_row) and self.safe_has(next_row + diff_col, next_col - diff_row):
                                    squares += 1
                                    # print(f"({row},{col}), ({next_row},{next_col}),({row+diff_col},{col-diff_row}),({next_row+diff_col},{next_col-diff_row})")
        return squares



if __name__ == "__main__":
    import sys
    print("================== STEP 1 ==================")
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r") as file:
            map = []
            for line in file:
                map.append(line.strip())
            print(solution1(map))
    else:
        from maps import maps
        for key in maps:
            print(f"Results: {key}")
            for map in maps[key]:
                result = solution1(map)
                print("OK" if key == result else "FAIL!")

    print("================== STEP 2 ==================")
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r") as file:
            map = []
            for line in file:
                map.append(line.strip())
            print(Solution2(map).solution())
    else:
        from maps2 import maps2
        for key in maps2:
            print(f"Results: {key}")
            for map in maps2[key]:
                result = Solution2(map).solution()
                print("OK" if key == result else f"FAIL! (returned {result} instead of {key})")
