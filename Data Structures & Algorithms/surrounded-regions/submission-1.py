class Solution:
    def solve(self, board: List[List[str]]) -> None:
        # iterate through the grid -> if I stumble upon an O -> bfs to find the actual contents of the region -> once i've detemined the

        # or maybe I can work backwards -> since I know that if there is an O at the edge,
        # any region tied to those O's CANNOT be surrounded -> everything else must be surrounded.
        # therefore iterate through the edges of the board

        untouchable_squares = set()

        def bfs(i, j):
            untouchable_squares.add((i, j))
            q = deque([(i, j)])

            while q:
                i, j = q.popleft()
                print(i, j)
                for ni, nj in [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]:
                    if (ni, nj) not in untouchable_squares:
                        if 0 <= ni < len(board) and 0 <= nj < len(board[0]):
                            if board[ni][nj] == 'O':
                                untouchable_squares.add((ni, nj))
                                q.append((ni, nj))

        # capture the top and bottom rows first
        for i in [0, len(board) - 1]:
            for j in range(len(board[0])):
                if board[i][j] == 'O':
                    if (i, j) not in untouchable_squares:
                        bfs(i, j)

        # left and right edges
        for j in [0, len(board[0]) - 1]:
            for i in range(len(board)):
                if board[i][j] == 'O':
                    if (i, j) not in untouchable_squares:
                        bfs(i, j)
        print(untouchable_squares)

        # with the untouchable_squares found:
        for i in range(len(board)):
            for j in range(len(board[0])):
                if (i, j) not in untouchable_squares:
                    board[i][j] = 'X'
