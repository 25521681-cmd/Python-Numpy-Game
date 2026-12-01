import numpy as np

def roll_dice():
        dice_roll = np.random.default_rng()
        while True:
            roll = str(input('Click 1 to roll, 0 to exit: '))
            if roll == '0': break
            elif roll != '1':
                print('Invalid input, please try again') 
                continue
            roll = int(roll)
            result = dice_roll.integers(1,7)
            if result == 1: print('⚀')
            elif result == 2: print('⚁')
            elif result == 3: print('⚂')
            elif result == 4: print('⚃')
            elif result == 5: print('⚄')
            else: print('⚅')
        print('Thanks for playing the game!')

if __name__ == '__main__':
     roll_dice()

        
