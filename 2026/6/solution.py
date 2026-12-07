import copy
from math import sqrt

def fillmap(input: str) -> dict[int, list[int]]:
    result = {}
    for line in input.strip().splitlines():
        node, nodes = line.split("-", 1)
        for n in nodes.split(","):

            if result.get(node) is None:
                result[node] = [n]
            else:
                result[node].append(n)

            if result.get(n) is None:
                result[n] = [node]
            else:
                result[n].append(node)

    return result

def reduce(input: dict[int, list[int]]) -> dict[int, list[int]]:
    del_nodes = []
    result = {}
    for key, nodes in input.items():
        if len(nodes) <= 3:
            del_nodes.append(key)
        else:
            result[key] = nodes

    for del_node in del_nodes:
        for key, nodes in result.items():
            if del_node in nodes:
                nodes.remove(del_node)

    return result

def info(map: dict[int, list[int]]):
    sizes = {}
    for k,v in map.items():
        if len(v) in sizes.keys():
            sizes[len(v)] += 1
        else :
            sizes[len(v)] = 1
    #print(f"MAP: {map}")
    print(f"LENGTH: {len(map.keys())}")
    print(f"SIZES: {sizes}")


def find_node(map: dict[int, list[int]], conn_num: int, with_id: list[int]) -> dict[int, list[int]]:
    search = set(with_id)
    # print(f"looking for conn #{conn_num} with id {with_id}")
    common = 0
    result = None
    for key, nodes in map.items():
        if len(nodes) == conn_num:
            # print(f"checking key: {key}, nodes: {nodes}")
            l = len(search.intersection(nodes))
            # print(f"len: {l}")
            if l > common:
                common = l
                result = key
                # print(f"found {key}")
    return result

def find_node_by_id(map: dict[int, list[int]], ids:list[int]) -> dict[int, list[int]]:
    # print(f"looking by ID #{ids}")
    for id in ids:
        if map.get(id) is not None:
            # print(f"found id: {id}")
            return id
    return None

def makegrid(input: dict[int, list[int]], first_corner: int) -> list[list[int]]:
    map = copy.deepcopy(input)

    corners = []
    for k,v in map.items():
        if len(v) == 2:
            corners.append(k)
    n = int(sqrt(len(map)))
    print(f"N={n}")
    print(f"CORNERS: {corners}")
    for i in range(len(corners)):
        print(f"#{corners[i]}: {map[corners[i]]}")

    # first row:
    row = [corners[first_corner]]
    del map[row[-1]]
    for col in range(1, n - 1):
        row.append(find_node(map, 3, [row[col - 1]]))
        del map[row[-1]]
    row.append(find_node(map, 2, [row[-1]]))
    del map[row[-1]]
    grid  = [row]
    # print(f"row: {row}, grid: {grid}")

    # All next rows:
    for r in range(1, n):
        row = [find_node_by_id(map, input[grid[r-1][0]])]
        del map[row[-1]]
        for c in range(1, n):
            row.append(find_node_by_id(map, list(set(input[row[c - 1]]).intersection(input[grid[r-1][c]]))))
            del map[row[-1]]
        grid.append(row)
        # print(f"row: {row}, grid: {grid}")

    return grid

def find_in_grid(grid, node):
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == node:
                return row, col
    raise ValueError("Node not found")

if __name__ == '__main__':

    import sys

    with open(sys.argv[1]) as f:
        input = f.read()
    map = fillmap(input)

    # # Part 1
    # info(map)
    # while len(map.keys()) != 1:
    #     map = reduce(map)
    #     info(map)
    # print(f"MAP: {map}")

    # Part 2

    hints_ex = {
        '1': (11, 20),
        '2': (10, 22),
        '3': (12, 20),
    }
    node_in_question_ex = '7'

    hints_prod = {
        '1': (47, 30),
        '2': (29, 59),
        '3': (56, 35),
    }
    node_in_question_prod = '2026'

    hints = hints_prod
    node_in_question = node_in_question_prod

    for i in range(4):
        grid = makegrid(map, i)
        print(f"corner #{i}")
        for node, coords in hints.items():
            row, col = find_in_grid(grid, node)
            print(f"delta: {coords[0] - row},{coords[1] - col}")

    corner_found = 1
    drow, dcol = 20, 26

    grid = makegrid(map, corner_found)
    row, col = find_in_grid(grid, node_in_question)
    print(f"result: ({row + drow}, {col + dcol})")





