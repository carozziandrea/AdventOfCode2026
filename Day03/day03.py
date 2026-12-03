class Point():
    def __init__(self, x, y):
        self.x = x
        self.y = y

with open('Day03/day03input.txt', 'r') as lines:
    tree_map = []
    for line in lines:
        tree_map.append(line.strip())

    squares_count = 0
    r = 0
    for row in tree_map:
        indices = [i for i, char in enumerate(row) if char == "#"]
        for first in range(len(indices)):
            for second in range(first + 1, len(indices)):
                a = Point(r, indices[first])
                b = Point(r, indices[second])
                c = Point(a.x + (b.y - a.y), a.y)
                d = Point(a.x + (b.y - a.y), b.y)

                if (
                    0 <= c.x < len(tree_map) and
                    0 <= c.y < len(tree_map[c.x]) and
                    0 <= d.x < len(tree_map) and
                    0 <= d.y < len(tree_map[d.x])
                ):
                    if tree_map[c.x][c.y] == '#' and tree_map[d.x][d.y] == '#':
                        squares_count += 1
        r+=1

    print(f"Part 1: {squares_count}")

    tree_points = {
        (row_index, column_index)
        for row_index, row in enumerate(tree_map)
        for column_index, character in enumerate(row)
        if character == "#"
    }

    found_squares = set()

    for point_index, (first_row, first_column) in enumerate(tree_points):
        for second_row, second_column in list(tree_points)[point_index + 1:]:
            row_distance = second_row - first_row
            column_distance = second_column - first_column

            perpendicular_row_distance = -column_distance
            perpendicular_column_distance = row_distance

            third_corner = (
                second_row + perpendicular_row_distance,
                second_column + perpendicular_column_distance,
            )
            fourth_corner = (
                first_row + perpendicular_row_distance,
                first_column + perpendicular_column_distance,
            )

            if third_corner in tree_points and fourth_corner in tree_points:
                square_corners = tuple(sorted((
                    (first_row, first_column),
                    (second_row, second_column),
                    third_corner,
                    fourth_corner,
                )))
                found_squares.add(square_corners)

    print(f"Part 2: {len(found_squares)}")