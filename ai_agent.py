import math

class AiAgent:
    def __init__(self, letter):
        self.letter = letter # The AI's letter (usually 'O')
        self.opponent_letter = 'X' if letter == 'O' else 'O'

    def get_best_move(self, game):
        # If it's the very first move of the game, take a corner (optimal/fast)
        if len(game.available_moves()) == 9:
            return 0 # Taking corner is a solid opening

        # Otherwise use Minimax
        minimax_result = self.minimax(game, self.letter)
        return minimax_result['position']

    def minimax(self, game, player):
        max_player = self.letter  # AI
        other_player = self.opponent_letter # Human

        # Base cases: check if previous move won or if draw
        if game.current_winner:
            if game.current_winner == max_player:
                return {'position': None, 'score': 1 * (game.num_empty_squares() + 1)}
            else:
                return {'position': None, 'score': -1 * (game.num_empty_squares() + 1)}
        elif not game.empty_squares():
            return {'position': None, 'score': 0}

        if player == max_player:
            best = {'position': None, 'score': -math.inf}  # Initialize strict/worse score to maximize
        else:
            best = {'position': None, 'score': math.inf}   # Initialize strict/worse score to minimize

        for possible_move in game.available_moves():
            # 1. Make a move/try a spot
            game.make_move(possible_move, player)
            
            # 2. Recurse using minimax to simulate the game after making that move
            sim_score = self.minimax(game, other_player)  # Alternate player

            # 3. Undo the move
            game.board[possible_move] = ' '
            game.current_winner = None
            sim_score['position'] = possible_move  # This represents the move optimal next step

            # 4. Update the dictionaries if necessary
            if player == max_player: # Maximizing player (AI)
                if sim_score['score'] > best['score']:
                    best = sim_score
            else: # Minimizing player (Opponent)
                if sim_score['score'] < best['score']:
                    best = sim_score
        
        return best
