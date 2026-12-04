

def check(candidate: str, code: str) -> str:
    for i in range(len(code)):
        if code[i] != '?':
            p = i % len(candidate)
            char = candidate[p]
            if char != '_':
                if char != code[i]:
                    return None
            else:
                candidate = candidate[0:p] + code[i] + candidate[p+1:]
    return candidate

def program(code: str) -> str:
    print(code)
    for i in range(len(code)):
        candidate = code[0:i+1].replace("?", "_")
        # print(f"candidate: {candidate}")
        if (result := check(candidate, code)) is not None:
            print(f"[{i + 1}] {result}")
            return result
    return None

def solution1(codes: list[str]) -> int:
    result = 0
    for code in codes:
        result = result + len(program(code))
    return result

if __name__ == "__main__":

    import sys
    print("================== STEP 1 ==================")
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r") as file:
            codes = []
            for line in file:
                codes.append(line.strip())
            print(solution1(codes))
    else:
        codes = [
            "rgbrgbrgbr",
            "?rv",
            "o??v???y",
            "??bg?v??",
            "??b?????",
            "???",
        ]
        print(solution1(codes))

    print("================== STEP 1 ==================")
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r") as file:
            codes = []
            for line in file:
                codes.append(line.strip())
            code = ''.join(codes)
            print(solution1([code]))
    else:
        code = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
        print(solution1([code]))
