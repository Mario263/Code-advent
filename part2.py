def count_mas(grid):
    #counting the occurences of XMAS in a grid
    rows = len(grid)
    cols = len(grid[0])
    target = "MAS"
    count = 0

    #the directions to check for xmas in a x shaped pattern
    directions = [
        (-1,1), # up left
        (1,-1), # down right
        (-1,-1), #down left
        (1,1), #up right 
    ]

    for row in range(1, rows-1):
        for col in range(1, cols-1):
            if grid[row][col] != "A":
                continue
            top_left = grid[row-1][col-1]
            top_right = grid[row-1][col+1]
            bottom_left = grid[row+1][col-1]
            bottom_right = grid[row+1][col+1]

            # Create the diagonal strings
            diagonal1 = top_left + "A" + bottom_right
            diagonal2 = top_right + "A" + bottom_left

            # Check if both diagonals are valid
            if (diagonal1 == "MAS" or diagonal1 == "SAM") and \
            (diagonal2 == "MAS" or diagonal2 == "SAM"):
                count += 1
    return count

def part2():

    with open('input-file', 'r') as f:
        grid = [line.strip() for line in f.readlines()]
    
    # Count all occurrences of MAS
    result = count_mas(grid)
    
    print(f"Total occurrences of MAS: {result}")


if __name__ == "__main__":
    part2()