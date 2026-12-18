def finite_automaton(text):
    # States: 0 (start), 1 (saw '0'), 2 (saw '01' - accepting)
    state = 0
    
    # Transitions: (current_state, char) -> next_state
    transitions = {
        (0, '0'): 1, (0, '1'): 0,
        (1, '0'): 1, (1, '1'): 2,
        (2, '0'): 1, (2, '1'): 0
    }
    
    for char in text:
        if (state, char) not in transitions:
            return False
        state = transitions[(state, char)]
        
    return state == 2


if __name__ == "__main__":
    print(finite_automaton("1101"))  # True
    print(finite_automaton("1100"))  # False
