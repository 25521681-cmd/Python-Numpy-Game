import numpy as np

def check_winner(board_game, character):
        for i in range(3):
             if np.all(board_game[i, :] == character): return True
             elif np.all(board_game[:, i] == character): return True
        if board_game[0,0] == board_game[1,1] == board_game[2,2] == character: return True
        elif board_game[0,2] == board_game[1,1] == board_game[2,0] == character: return True
        return False

if __name__ == '__main__':
     print('Instruction: This is a caro game, you at position (X), and bot at position (O)')
     rd = np.random.default_rng()
     board_game = np.array([['.', '.', '.'],['.', '.', '.'],
                            ['.', '.', '.']])
     enable_move, winner1, winner2 = 9, False, False
     while True:
          if enable_move == 0:
               print('Draw!')
               break
          player_move = list(map(int, input('Enter your move (row,col): ').split()))
          player_move = np.array(player_move)
          if np.min(player_move) < 0 or np.max(player_move) > 2:
               print('Invalid move, please try again.')
               continue
          elif board_game[player_move[0]][player_move[1]] != '.':
               print('Invalid move, please try again.')
               continue
          elif enable_move > 0:
               board_game[player_move[0]][player_move[1]] = 'X'
               enable_move -= 1
               winner1 = check_winner(board_game, 'X')
          if winner1 == True:
               print('You win!')
               break
          print('Bot is making move:')       
          bot_move = rd.integers(0,3, size = 2)
          while enable_move > 0 and board_game[bot_move[0]][bot_move[1]] != '.':
               bot_move = rd.integers(0,3, size = 2)
          if enable_move > 0:
               board_game[bot_move[0]][bot_move[1]] = 'O'
               enable_move -= 1
               winner2 = check_winner(board_game, 'O')
          if winner2 == True:
               print('Bot wins!')
               break
          print(board_game)

        
