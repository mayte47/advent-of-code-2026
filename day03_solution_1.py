def grid(field):
    grid_dict = {"#":set()}

    row_n = 0

    with open(field) as f:

        for line in f:
            row_n += 1
            column_m = 0

            line = str(line).strip()
            for i in range(len(line)):
                column_m += 1

                #every pair: row, column
                if line[i] == "#":
                    grid_dict["#"].add((row_n, i+1))

    return grid_dict, row_n, column_m


def find_squares_one(grid_dict, row_n, column_m, element):
    x, y = element
    number = 0

    if element == (row_n, column_m):
        return number


    #loop over distances from upper left corner
    for distance in range(1, column_m + 1):

        #coordinates of square corners
        up_ri_corner = (x + distance, y)
        bo_le_corner = (x, y + distance)
        bo_ri_corner = (x + distance, y + distance)

        #stops if coordinates of bottom right corner are outside grid
        if x + distance > row_n or y + distance > column_m:
            break

        #check if coordinates are in grid
        if up_ri_corner in grid_dict["#"] and bo_ri_corner in grid_dict["#"] and bo_le_corner in grid_dict["#"]:
            number += 1

    return number

def find_squares_all(field):
    grid_dict, row_n, column_m = grid(field)
    result = 0

    for element in grid_dict["#"]:
        result += find_squares_one(grid_dict, row_n, column_m, element)

    return result
