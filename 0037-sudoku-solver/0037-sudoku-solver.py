class Solution:
    def solveSudoku(self, board):

        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        empty = []

        # Preprocess the board
        for r in range(9):
            for c in range(9):

                num = board[r][c]
                b = (r // 3) * 3 + (c // 3)

                if num == '.':
                    empty.append((r, c))
                else:
                    rows[r].add(num)
                    cols[c].add(num)
                    boxes[b].add(num)

        def backtrack(pos):

            if pos == len(empty):
                return True

            # Find the empty cell with minimum possibilities
            best = pos
            best_choices = None

            for k in range(pos, len(empty)):

                r, c = empty[k]
                b = (r // 3) * 3 + (c // 3)

                choices = set("123456789") - rows[r] - cols[c] - boxes[b]

                if len(choices) == 0:
                    return False

                if best_choices is None or len(choices) < len(best_choices):
                    best = k
                    best_choices = choices

                if len(best_choices) == 1:
                    break

            # Swap the most constrained cell into current position
            empty[pos], empty[best] = empty[best], empty[pos]

            r, c = empty[pos]
            b = (r // 3) * 3 + (c // 3)

            for num in best_choices:

                board[r][c] = num

                rows[r].add(num)
                cols[c].add(num)
                boxes[b].add(num)

                if backtrack(pos + 1):
                    return True

                # Undo the choice
                board[r][c] = '.'

                rows[r].remove(num)
                cols[c].remove(num)
                boxes[b].remove(num)

            empty[pos], empty[best] = empty[best], empty[pos]

            return False

        backtrack(0)
        