import io

_maps = {
    1 : [
        """#...#
.....
.....
.....
#...#
""",
        """.#..#
.....
.....
.#..#
.....
""",
        """.....
.....
.##..
.##..
.....
""",
        """#.###
.##.#
##.##
.#.#.
.##.#
"""],
    2: [
        """#..#
.##.
.##.
#..#
""",
        """#...#
.....
..#.#
.....
#.#.#
""",
        """#...#..
.......
..#...#
.......
#...#..
.......
..#...#
""",
    """.##..
.##.#
.....
#.##.
..##.
""",
    ],
    5: [
"""#.#.#
.....
#.#.#
.....
#.#.#
""",
    ],
    30: [
        """#####
#####
#####
#####
#####
""",
    ]
}

def convertmap(_maps):
    result = {
    }

    for (key, maps) in _maps.items():
        values = []
        for map in maps:
            mapaslist = []
            for line in io.StringIO(map).readlines():
                mapaslist.append(line.strip())
            values.append(mapaslist)
        result[key] = values
    return result

maps = convertmap(_maps)
