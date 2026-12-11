class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # get the list of all possible starts
        rows, cols = len(board), len(board[0])
        if rows * cols < len(word): return False
        q = []
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == word[0]:
                    q.append((i,j))

        for (i, j) in q:
            visited = set((i, j))

            def backtrack(i, j, visited, wordIdx):
                if wordIdx == len(word):
                    return True

                nextCandidates = []
                
                for ni, nj in [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]:
                    if (ni, nj) not in visited:
                        if 0 <= ni < len(board) and 0 <= nj < len(board[0]):
                            if board[ni][nj] == word[wordIdx]:
                                nextCandidates.append((ni, nj))
                
                if not nextCandidates: return False

                for (ni, nj) in nextCandidates:
                    visited.add((ni, nj))
                    if backtrack(ni, nj, visited, wordIdx + 1):
                        return True
                    visited.remove((ni, nj))
                        
                return False
            if backtrack(i, j, visited, 1):
                return True
        return False
                


