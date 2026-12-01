with open('Day01/day01input.txt', 'r') as lines:
    occs = {}
    for line in lines:
        curr = int(line.strip())
        occs[curr] = occs.get(curr, 0) + 1

    items = sorted(occs.items(), key=lambda occ: occ[1], reverse=True)
    print("Part 1: " + str(items[0][0] * items[1][0] * items[2][0]))
    print("Part 2: " + str(items[-1][0] * items[-2][0] * items[-3][0]))