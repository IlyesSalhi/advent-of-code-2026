START_COLOR = "r"
COLORS = "roygbv"
COLORS_SORTED = "rvbgyo"

def main():
    with open('puzzle.txt') as f:
        puzzle = f.read().strip()
    
    pattern = {}
    for i in range(len(COLORS)): pattern[COLORS[i]] = i
    current_color = START_COLOR
    distance = 0
    colors_occurences = {}
    for i in range(len(COLORS)): colors_occurences[COLORS_SORTED[i]] = 0
    sorted_puzzle = ''
    for char in puzzle :
         colors_occurences[char] +=1
    for s,t in colors_occurences.items():
        count = t
        for h in range(count):
            sorted_puzzle += s
    for x in sorted_puzzle:
        if (current_color == x) : distance += len(COLORS)
        else:
            distance += (pattern[x] - pattern[current_color]) % 6
            current_color = x
    print(distance)

if __name__ == "__main__":
    main()
