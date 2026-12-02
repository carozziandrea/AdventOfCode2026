with open('Day02/day02input.txt', 'r') as lines:
    waypoints = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }
    total_steps = 0
    curr = 'r'
    for line in lines:
        for ch in line:
            if curr == ch:
                total_steps += 6
            else:
                total_steps += waypoints[ch] - waypoints[curr]
            curr = ch
    print(f"Part 1: {total_steps}")

with open('Day02/day02input.txt', 'r') as lines:
    occs = {}
    curr = 'r'
    total_distance = 0
    for line in lines:
        for ch in line:
            occs[ch] = occs.get(ch, 0) + 1
        #occs = {r: 2, b: 2, y: 2}
        while occs:
            dist = {}
            for k, v in occs.items():
                if curr == k:
                    dist[k] = (dist.get(k, 0) + 6)
                else:
                    dist[k] = dist.get(k, 0) + (waypoints[k] - waypoints[curr])
                if dist[k] < 0:
                    dist[k] = dist[k] + 6
            #dist = {r: 6, b: 4, y: 2}
            items = sorted(dist.items(), key=lambda d: d[1], reverse=True)
            #items = [(r, 6), (b, 4), (y, 2)]
            total_distance += items[0][1]
            curr = items[0][0]
            occs[items[0][0]] -= 1
            if occs[items[0][0]] == 0:
                occs.pop(items[0][0])
    print(f"Part 2: {total_distance}")       