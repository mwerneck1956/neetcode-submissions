class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        return (
            self.validateRows(board)
            and self.validateColumns(board)
            and self.validateSubGrids(board)
        )

    def validateRows(self, board):
        for i in range(9):
            lineElements = set()

            for j in range(9):
                value = board[i][j]

                if value == '.':
                    continue

                if value in lineElements:
                    return False

                lineElements.add(value)

        return True

    def validateColumns(self, board):
        for i in range(9):
            columnElements = set()

            for j in range(9):
                value = board[j][i]

                if value == '.':
                    continue

                if value in columnElements:
                    return False

                columnElements.add(value)

        return True

    def validateSubGrids(self, board):
        for block in range(9):
            blockElements = set()

            for i in range(3):
                for j in range(3):
                    row = (block // 3) * 3 + i
                    column = (block % 3) * 3 + j

                    value = board[row][column]

                    if value == '.':
                        continue

                    if value in blockElements:
                        return False

                    blockElements.add(value)

        return True