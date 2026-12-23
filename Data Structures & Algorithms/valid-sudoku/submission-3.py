class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        return self.validateSubGrids(board)
        
    def validateSubGrids(self, board):
        columnElements = [set() for _ in range(9)]
        rowElements = [set() for _ in range(9)]


        for block in range(9):
            blockElements = set()

            for i in range(3):
                for j in range(3):
                    row = (block // 3) * 3 + i
                    column = (block % 3) * 3 + j

                    value = board[row][column]
            

                    if value == '.':
                        continue

                    if value in blockElements or value in columnElements[column] or value in rowElements[row]:
                        return False

        
                    rowElements[row].add(value)
                    columnElements[column].add(value)
                    blockElements.add(value)

        return True