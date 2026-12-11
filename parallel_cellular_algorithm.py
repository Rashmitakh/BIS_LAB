
def calculate_cost(grid):

    total_cost = 0

    for i in range(rows):
        for j in range(cols):

            neighbor_wait = []

            for di, dj in [
                (-1, 0), (1, 0),
                (0, -1), (0, 1)
            ]:
                ni, nj = i + di, j + dj

                if 0 <= ni < rows and 0 <= nj < cols:
                    wait = traffic[ni][nj] * (
                        1 - grid[ni][nj] / max_green
                    )
                    neighbor_wait.append(wait)

            avg_wait = (
                np.mean(neighbor_wait)
                if neighbor_wait else 0
            )

            effective_demand = (
                traffic[i][j] + neighbor_weight * avg_wait
            )

            g = grid[i][j]

            total_cost += (
                effective_demand / (g + 1)
                + penalty * g**2
            )

    return total_cost
