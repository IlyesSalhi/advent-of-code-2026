def main():
    with open("puzzle3.txt") as f:
        text = f.read()
    splitlines = text.splitlines()
    s = set()
    for index,lines in enumerate(splitlines):
        for col,ch in enumerate(lines):
            if (ch == '#'): s.add((index,col))
    count = 0
    for r,c in s:
        for d in range(1,len(splitlines)):
            if ((r, c+d) in s and (r+d, c) in s and (r+d, c+d) in s): count +=1
    print(count)
if __name__ == "__main__":
    main()
