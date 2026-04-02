states = ['WA','NT','Q','SA','NSW','V','T']

neighbors = {
    'WA': ['NT','SA'],
    'NT': ['WA','SA','Q'],
    'SA': ['WA','NT','Q','NSW','V'],
    'Q': ['NT','SA','NSW'],
    'NSW': ['Q','SA','V'],
    'V': ['SA','NSW'],
    'T': []
}

colors = ['Red','Green','Blue']

assignment = {}

def is_valid(state, color):
    for n in neighbors[state]:
        if n in assignment and assignment[n] == color:
            return False
    return True

def solve():
    if len(assignment) == len(states):
        return True
    
    state = states[len(assignment)]
    
    for color in colors:
        if is_valid(state, color):
            assignment[state] = color
            if solve():
                return True
            del assignment[state]
    
    return False

solve()
print(assignment)

