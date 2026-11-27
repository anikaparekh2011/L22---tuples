def palind(r):
    e = len(r) -1
    s = 0 
    while (s < e):
        if r[s] != r[e]:
            return False
        else:
            s = s + 1
            e = e - 1
    return True

r = (1, 2, 3)

if palind(r):
    print("this is a flip flop")
else:
    print("this is not a flip flop")