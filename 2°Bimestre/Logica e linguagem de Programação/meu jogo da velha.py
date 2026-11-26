t = ['.'] * 9
v =[(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

for i in range(9):
    print(f"{t[0:3]}\n{t[3:6]}\n{t[6:9]}")
    j = 'X' if i % 2 == 0 else 'O'
    
    while True:
        p = int(input(f"{j} (1-9): ")) - 1
        if 0 <= p <= 8 and t[p] == '.':
            t[p] = j
            break
            
    if any(t[a] == t[b] == t[c] != '.' for a, b, c in v):
        print(f"{t[0:3]}\n{t[3:6]}\n{t[6:9]}\n{j} venceu!")
        break
else:
    print("Empate!")