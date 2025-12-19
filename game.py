def minimax_value(state):
    
    memo = {}
    
    def max_value(state):
        piles, player = state
        
        state_key = (tuple(piles), player)
        
        if state_key in memo:
            return memo[state_key]
        
        if not piles:
            return 1  
        
        v = float('-inf')
        
        for successor in get_successors(state):
            v = max(v, min_value(successor))
        
        memo[state_key] = v
        return v
    
    def min_value(state):
        piles, player = state
        
        state_key = (tuple(piles), player)
        
        if state_key in memo:
            return memo[state_key]
        
        if not piles:
            return -1 
        
        v = float('inf')
        
        for successor in get_successors(state):
            v = min(v, max_value(successor))
        
        memo[state_key] = v
        return v
    
    def get_successors(state):
        piles, player = state
        next_player = 1 if player == 2 else 2
        successors = []
        
        for i, pile_size in enumerate(piles):
            for sticks_to_remove in [1, 2, 3]:
                if sticks_to_remove <= pile_size:
                    
                    new_piles = piles.copy()
                    new_piles[i] -= sticks_to_remove
                    
                    new_piles = [p for p in new_piles if p > 0]
                    
                    new_piles.sort(reverse=True)
                    
                    successors.append((new_piles, next_player))
        
        return successors
    
    piles, player = state
    
    if player == 1:
        return max_value(state)
    else:
        return min_value(state)

def minimax_prune_v1(state):
    memo = {}
    
    def max_value_prune(state, alpha, beta):
        piles, player = state
        
        state_key = (tuple(piles), player)
        
        if state_key in memo:
            return memo[state_key]
        
        if not piles:
            return 1  
        
        v = float('-inf')
        
        for successor in get_successors(state):
            v = max(v, min_value_prune(successor, alpha, beta))
            
            if v >= beta:
                return v
            
            alpha = max(alpha, v)
        
        memo[state_key] = v
        return v
    
    def min_value_prune(state, alpha, beta):
        piles, player = state
        
        state_key = (tuple(piles), player)
        
        if state_key in memo:
            return memo[state_key]
        
        if not piles:
            return -1 
        
        v = float('inf')
        
        for successor in get_successors(state):
            v = min(v, max_value_prune(successor, alpha, beta))
            
            if v <= alpha:
                return v
            
            beta = min(beta, v)
        
        memo[state_key] = v
        return v
    
    def get_successors(state):
        piles, player = state
        next_player = 1 if player == 2 else 2
        successors = []
        
        for i, pile_size in enumerate(piles):
            for sticks_to_remove in [1, 2, 3]:
                if sticks_to_remove <= pile_size:
                    
                    new_piles = piles.copy()
                    new_piles[i] -= sticks_to_remove
                    
                    new_piles = [p for p in new_piles if p > 0]
                    
                    new_piles.sort(reverse=True)
                    
                    successors.append((new_piles, next_player))
        
        return successors
    
    piles, player = state
    
    if player == 1:
        return max_value_prune(state, float('-inf'), float('inf'))
    else:
        return min_value_prune(state, float('-inf'), float('inf'))
    

    




###############################GAME###################################

def get_successors(state):
        piles, player = state
        next_player = 1 if player == 2 else 2
        successors = []
        
        for i, pile_size in enumerate(piles):
            for sticks_to_remove in [1, 2, 3]:
                if sticks_to_remove <= pile_size:
                    
                    new_piles = piles.copy()
                    new_piles[i] -= sticks_to_remove
                    
                    new_piles = [p for p in new_piles if p > 0]
                    
                    #new_piles.sort(reverse=True)
                    
                    successors.append((new_piles, next_player))
        
        return successors

def minimax_prune(state):
    memo = {}

    def max_value_prune(state, alpha, beta):
        piles, player = state
        state_key = (tuple(piles), player)

        if state_key in memo:
            return memo[state_key]

        if not piles:
            return None, 1  # No move possible, return game-ending score

        v = float('-inf')
        best_move = None

        for successor in get_successors(state):
            _, min_val = min_value_prune(successor, alpha, beta)
            if min_val > v:
                v = min_val
                best_move = successor  # Store the best move
            
            if v >= beta:
                return best_move, v
            
            alpha = max(alpha, v)

        memo[state_key] = (best_move, v)
        return best_move, v

    def min_value_prune(state, alpha, beta):
        piles, player = state
        state_key = (tuple(piles), player)

        if state_key in memo:
            return memo[state_key]

        if not piles:
            return None, -1  # No move possible, return game-ending score

        v = float('inf')
        best_move = None

        for successor in get_successors(state):
            _, max_val = max_value_prune(successor, alpha, beta)
            if max_val < v:
                v = max_val
                best_move = successor  # Store the best move
            
            if v <= alpha:
                return best_move, v
            
            beta = min(beta, v)

        memo[state_key] = (best_move, v)
        return best_move, v
    
    def get_successors(state):
        piles, player = state
        next_player = 1 if player == 2 else 2
        successors = []
        
        for i, pile_size in enumerate(piles):
            for sticks_to_remove in [1, 2, 3]:
                if sticks_to_remove <= pile_size:
                    
                    new_piles = piles.copy()
                    new_piles[i] -= sticks_to_remove
                    
                    new_piles = [p for p in new_piles if p > 0]
                    
                    new_piles.sort(reverse=True)
                    
                    successors.append((new_piles, next_player))
        
        return successors

    piles, player = state
    if player == 1:
        return max_value_prune(state, float('-inf'), float('inf'))
    else:
        return min_value_prune(state, float('-inf'), float('inf'))

    
# Main function to run game
import random

def Nim():
    # initial variables
    initialState = []
    state = ()

    print("Let's play Nim")

    # Add try catch to ensure only valid values are accepted
    valid = False
    while valid==False:
        try:
            # Get piles and sticks
            numPiles = input("How many piles initially? ")
            maxSticks = input("Maximum number of sticks? ")

            # Create initial state
            for i in range(int(numPiles)):
                # Use random numbers to generate random number of sticks
                sticks = random.randint(1,int(maxSticks))
                initialState.append(sticks)

            # set first or second go and create state
            print("The intial state is " + str(initialState))
            print("Do you want to play a) first or b) second")
            turn = input("Enter a or b")
            if(str(turn).lower() ==  "a"):
                state = (initialState,1) #user is always MAX player
                valid = True

            elif(str(turn).lower() == "b"):
                state = (initialState,2) #AI is always MIN player
                valid = True

            else:
                raise ValueError("Invalid Input")
        except ValueError:
            print("invalid input, please re-enter")

    # Return state so we can start game
    return state

# THe user turn, let them choose
def userturn(state):
    # Get possible next states
    succ = get_successors(state)  # Use your existing function

    if not succ:
        return state  # No valid moves, return current state

    # Print available moves
    print("Available moves:")
    for i, move in enumerate(succ):
        print(f"{i}: {move[0]}")  # Show pile configuration after move

    # Ask player to choose a move
    valid = False
    while not valid:
        try:
            choice = int(input("Enter the number of your chosen move: "))
            if 0 <= choice < len(succ):
                state = succ[choice]  # Set the new state
                valid = True
            else:
                print("Invalid choice, try again.")
        except ValueError:
            print("Please enter a valid number.")

    return state


def AI_player_basic(state) :
    best_move, _ = minimax_prune(state)
    return best_move

# Given a state, start the game
def game_begin(state):
    game_state = state
    print("Game start", game_state)

    while game_state[0] != []:  # While there are still piles

        if game_state[1] == 1:
            game_state = userturn(game_state)  # Player's turn
        else:
            game_state = AI_player_basic(game_state)  # AI's turn

        print("State is", game_state)

    # Announce the winner
    if game_state[1] == 1:
        print("You win!")
    else:
        print("AI wins!")


# Game, get state
init_state = Nim()
game_begin(init_state)