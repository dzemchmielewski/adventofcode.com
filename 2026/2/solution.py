import sys

WAYPOINTS = "roygbv"
GROUP_SIZE = len(WAYPOINTS)

def dist(fromm: int, to: int) -> int:
    return ((to - fromm + GROUP_SIZE - 1) % GROUP_SIZE) + 1

def solution1(program: str):
    sum, position = 0, 0
    for step in program:
        dest = WAYPOINTS.index(step)
        sum += dist(position, dest)
        # print(f"step: {step}, dest: {dest}, dist: {dist(position, dest)}, sum: {sum}")
        position = dest
    return sum

def solution2(program: str):
    # print (f"--- {program} ---")
    sum, position = 0, 0
    for step in "rvbgyo":
        c = program.count(step)
        if c > 0:
            dest = WAYPOINTS.index(step)
            distance = dist(position, dest)
            sum += distance
            sum += (c-1) * GROUP_SIZE
            # print(f"step: {step}, count: {c}, dist: {distance}, sum: {sum}")
            position = dest
    return sum


if __name__ == "__main__":
    print("STEP 1")
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r") as file:
            program = file.readline().strip()
            print(solution1(program))
    else:
        for program in ["obbvb", "roygbv", "vbgyor", "vvvvvv"]:
            print(f"{program} -> {solution1(program)}")

    print("STEP 2")
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r") as file:
            program = file.readline().strip()
            print(solution2(program))
    else:
        for program in ["rybryb", "vrvbvg", "groovyyoyo", "roygbvroygbvroygbv"]:
            print(f"{program} -> {solution2(program)}")

    # print(f"rrbbyy -> {solution1('rrbbyy')}")