def flood_fill(image, sr, sc, color):
    old = image[sr][sc]

    if old == color:
        return image

    def fill(r, c):
        # stop outside the grid
        if r < 0 or r >= len(image) or c < 0 or c >= len(image[0]):
            return

        # stop if the cell is not the old colour
        if image[r][c] != old:
            return

        # paint the cell
        image[r][c] = color

        # fill the four neighbours
        fill(r + 1, c)
        fill(r - 1, c)
        fill(r, c + 1)
        fill(r, c - 1)

    fill(sr, sc)
    return image


print(flood_fill([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2))
print(flood_fill([[0, 0, 0], [0, 0, 0]], 0, 0, 0))