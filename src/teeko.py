import copy
import random

class TeekoPlayer:
    """ An object representation for an AI game player for the game Teeko.
    """
    pieces = ['b', 'r']
    max_depth = 3

    def __init__(self):
        """ Initializes a TeekoPlayer object by randomly selecting red or black as its
        piece color.
        """
        self.board = [[' ' for j in range(5)] for i in range(5)]
        self.my_piece = random.choice(self.pieces)
        self.opp = self.pieces[0] if self.my_piece == self.pieces[1] else self.pieces[1]

    def make_move(self, state):
        """ Selects a (row, col) space for the next move using minimax search.
        Assumes it is this player's turn to move.

        Args:
            state (list of lists): the current state of the game as saved in this
                TeekoPlayer object. This is NOT assumed to be a copy and is not
                modified here; successors are generated on deep copies instead.

                In the "drop phase", the state contains fewer than 8 pieces (cells
                that are not ' ').

        Return:
            move (list): a list of move tuples of the form
                    [(row, col), (source_row, source_col)]
                where (row, col) is the location to place a piece and the optional
                (source_row, source_col) is the piece being relocated (move phase).
                In the drop phase, this list contains ONLY the first tuple.
        """

        _, best_move = self.max_value(state, 0, float('-inf'), float('inf'))
    
        if best_move is None:
            successors = self.succ(state, self.my_piece)
            if successors:
                best_move = successors[0][1]
            else:
                
                for r in range(5):
                    for c in range(5):
                        if state[r][c] == ' ':
                            best_move = [(r, c)]
                            break
                    if best_move:
                        break

        return best_move


        

    def succ(self, state, my_piece):
        """ Generates the list of valid successor states for the given piece.

        During the drop phase each empty cell is a candidate placement; during
        the move phase each of the piece's markers may slide to an adjacent
        empty cell (including diagonals). Returns a list of (new_state, move)
        pairs, where move is in the same format returned by make_move().
        """
        successors = []

        piece_count = 0
        for r in range(5):
            for c in range(5):
                if state[r][c] != ' ':
                    piece_count += 1

        drop_phase = (piece_count < 8)

        if drop_phase:
            for r in range(5):
                for c in range(5):
                    if state[r][c] == ' ':
                        new_state = copy.deepcopy(state)
                        new_state[r][c] = my_piece
                        move = [(r, c)]
                        successors.append((new_state, move))
        else:
            for r in range(5):
                for c in range(5):
                    if state[r][c] == my_piece:
                        for dr in (-1, 0, 1):
                            for dc in (-1, 0, 1):
                                if dr == 0 and dc == 0:
                                    continue
                                nr = r + dr
                                nc = c + dc
                                if 0 <= nr < 5 and 0 <= nc < 5:
                                    if state[nr][nc] == ' ':
                                        new_state = copy.deepcopy(state)
                                        new_state[r][c] = ' '
                                        new_state[nr][nc] = my_piece
                                        move = [(nr, nc), (r, c)]
                                        successors.append((new_state, move))

        return successors
    
    def opponent_move(self, move):
        """ Validates the opponent's next move against the internal board representation.

        Args:
            move (list): a list of move tuples such that its format is
                    [(row, col), (source_row, source_col)]
                where the (row, col) tuple is the location to place a piece and the
                optional (source_row, source_col) tuple contains the location of the
                piece the AI plans to relocate (for moves after the drop phase). In
                the drop phase, this list should contain ONLY THE FIRST tuple.
        """
        # validate input
        if len(move) > 1:
            source_row = move[1][0]
            source_col = move[1][1]
            if source_row != None and self.board[source_row][source_col] != self.opp:
                self.print_board()
                print(move)
                raise Exception("You don't have a piece there!")
            if abs(source_row - move[0][0]) > 1 or abs(source_col - move[0][1]) > 1:
                self.print_board()
                print(move)
                raise Exception('Illegal move: Can only move to an adjacent space')
        if self.board[move[0][0]][move[0][1]] != ' ':
            raise Exception("Illegal move detected")
        # make move
        self.place_piece(move, self.opp)

    def place_piece(self, move, piece):
        """ Modifies the board representation using the specified move and piece

        Args:
            move (list): a list of move tuples such that its format is
                    [(row, col), (source_row, source_col)]
                where the (row, col) tuple is the location to place a piece and the
                optional (source_row, source_col) tuple contains the location of the
                piece the AI plans to relocate (for moves after the drop phase). In
                the drop phase, this list should contain ONLY THE FIRST tuple.

                This argument is assumed to have been validated before this method
                is called.
            piece (str): the piece ('b' or 'r') to place on the board
        """
        if len(move) > 1:
            self.board[move[1][0]][move[1][1]] = ' '
        self.board[move[0][0]][move[0][1]] = piece

    def print_board(self):
        """ Formatted printing for the board """
        for row in range(len(self.board)):
            line = str(row)+": "
            for cell in self.board[row]:
                line += cell + " "
            print(line)
        print("   A B C D E")

    
    def heuristic_game_value(self, state):
        """ Estimates the value of a non-terminal board in the range (-1, 1).

        Terminal states defer to game_value(). Otherwise, scores the board by the
        best unobstructed line (4-in-a-row or 2x2 box) each player is building
        toward, and returns the normalized difference (mine minus opponent's).

        Args:
        state (list of lists): either the current state of the game as saved in
            this TeekoPlayer object, or a generated successor state.

        Returns:
            float heuristic_val (heuristic computed for the game state)
        """

        gv = self.game_value(state)
        if gv != 0:
            return float(gv)

        lines = []

        for r in range(5):
            for c in range(2): 
                lines.append([(r, c + i) for i in range(4)])

        for c in range(5):
            for r in range(2):  
                lines.append([(r + i, c) for i in range(4)])

        for r in range(2):     
            for c in range(2): 
                lines.append([(r + i, c + i) for i in range(4)])

        for r in range(3, 5):  
            for c in range(2):  
                lines.append([(r - i, c + i) for i in range(4)])

        for r in range(4):      
            for c in range(4):  
                lines.append([(r, c), (r, c + 1),
                              (r + 1, c), (r + 1, c + 1)])

        best_my = 0
        best_opp = 0

        for line in lines:
            cells = [state[r][c] for (r, c) in line]

            if self.my_piece in cells and self.opp in cells:
                continue

            my_count = cells.count(self.my_piece)
            opp_count = cells.count(self.opp)

            if opp_count == 0 and my_count > best_my:
                best_my = my_count
            if my_count == 0 and opp_count > best_opp:
                best_opp = opp_count

        return float(best_my - best_opp) / 4.0
 
    def game_value(self, state):
        """ Checks the board for a win condition.

        Args:
        state (list of lists): either the current state of the game as saved in
            this TeekoPlayer object, or a generated successor state.

        Returns:
            int: 1 if this TeekoPlayer wins, -1 if the opponent wins, 0 if no winner
        """
        
        def has_won(piece):
            for r in range(5):
                for c in range(2):
                    if all(state[r][c + i] == piece for i in range(4)):
                        return True

            for c in range(5):
                for r in range(2):
                    if all(state[r + i][c] == piece for i in range(4)):
                        return True

            for r in range(2):
                for c in range(2):
                    if all(state[r + i][c + i] == piece for i in range(4)):
                        return True

            for r in range(3, 5):
                for c in range(2):
                    if all(state[r - i][c + i] == piece for i in range(4)):
                        return True
                    
            for r in range(4):
                for c in range(4):
                    if (state[r][c] == piece and
                        state[r][c + 1] == piece and
                        state[r + 1][c] == piece and
                        state[r + 1][c + 1] == piece):
                        return True

            return False

        if has_won(self.my_piece):
            return 1
        if has_won(self.opp):
            return -1
        return 0  
    
    
    def max_value(self, state, depth, alpha, beta):
        """ Maximizing (this player) step of minimax with alpha-beta pruning.

        Args:
            state: the board to evaluate.
            depth: current search depth (search stops at self.max_depth).
            alpha, beta: the current alpha-beta window.

        Returns:
            (value, move): the best achievable value and the move that reaches it
            (move is None at terminal/leaf states).
        """
        gv = self.game_value(state)
        if gv != 0 or depth == self.max_depth:
            return self.heuristic_game_value(state), None

        best_val = float('-inf')
        best_move = None

        successors = self.succ(state, self.my_piece)
        if not successors:
            return self.heuristic_game_value(state), None

        for succ_state, move in successors:
            val, _ = self.min_value(succ_state, depth + 1, alpha, beta)
            if val > best_val:
                best_val = val
                best_move = move
            alpha = max(alpha, best_val)
            if alpha >= beta:
                break  # beta cutoff

        return best_val, best_move

    def min_value(self, state, depth, alpha, beta):
        """ Minimizing (opponent) step of minimax with alpha-beta pruning.

        Returns:
            (value, move) where value is the best achievable value for the
            opponent; move is not used by the caller.
        """
        gv = self.game_value(state)
        if gv != 0 or depth == self.max_depth:
            return self.heuristic_game_value(state), None

        best_val = float('inf')
        best_move = None

        successors = self.succ(state, self.opp)
        if not successors:
            return self.heuristic_game_value(state), None

        for succ_state, move in successors:
            val, _ = self.max_value(succ_state, depth + 1, alpha, beta)
            if val < best_val:
                best_val = val
                best_move = move
            beta = min(beta, best_val)
            if alpha >= beta:
                break  # alpha cutoff

        return best_val, best_move



############################################################################
#
# THE FOLLOWING CODE IS FOR SAMPLE GAMEPLAY ONLY
#
############################################################################
def main():
    print('Hello, this is Samaritan')
    ai = TeekoPlayer()
    piece_count = 0
    turn = 0

    # drop phase
    while piece_count < 8 and ai.game_value(ai.board) == 0:

        # get the player or AI's move
        if ai.my_piece == ai.pieces[turn]:
            ai.print_board()
            move = ai.make_move(ai.board)
            ai.place_piece(move, ai.my_piece)
            print(ai.my_piece+" moved at "+chr(move[0][1]+ord("A"))+str(move[0][0]))
        else:
            move_made = False
            ai.print_board()
            print(ai.opp+"'s turn")
            while not move_made:
                player_move = input("Move (e.g. B3): ")
                while player_move[0] not in "ABCDE" or player_move[1] not in "01234":
                    player_move = input("Move (e.g. B3): ")
                try:
                    ai.opponent_move([(int(player_move[1]), ord(player_move[0])-ord("A"))])
                    move_made = True
                except Exception as e:
                    print(e)

        # update the game variables
        piece_count += 1
        turn += 1
        turn %= 2

    # move phase - can't have a winner until all 8 pieces are on the board
    while ai.game_value(ai.board) == 0:

        # get the player or AI's move
        if ai.my_piece == ai.pieces[turn]:
            ai.print_board()
            move = ai.make_move(ai.board)
            ai.place_piece(move, ai.my_piece)
            print(ai.my_piece+" moved from "+chr(move[1][1]+ord("A"))+str(move[1][0]))
            print("  to "+chr(move[0][1]+ord("A"))+str(move[0][0]))
        else:
            move_made = False
            ai.print_board()
            print(ai.opp+"'s turn")
            while not move_made:
                move_from = input("Move from (e.g. B3): ")
                while move_from[0] not in "ABCDE" or move_from[1] not in "01234":
                    move_from = input("Move from (e.g. B3): ")
                move_to = input("Move to (e.g. B3): ")
                while move_to[0] not in "ABCDE" or move_to[1] not in "01234":
                    move_to = input("Move to (e.g. B3): ")
                try:
                    ai.opponent_move([(int(move_to[1]), ord(move_to[0])-ord("A")),
                                    (int(move_from[1]), ord(move_from[0])-ord("A"))])
                    move_made = True
                except Exception as e:
                    print(e)

        # update the game variables
        turn += 1
        turn %= 2

    ai.print_board()
    if ai.game_value(ai.board) == 1:
        print("AI wins! Game over.")
    else:
        print("You win! Game over.")


if __name__ == "__main__":
    main()
