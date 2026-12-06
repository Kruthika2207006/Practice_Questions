s = input().strip()
best = 0
best_start = 0
current = 0
start = 0
for i in range(len(s)):
    if s[i] == '0':
        if current == 0:
            start = i + 1        
        current = current + 1
        if current > best:         
            best = current
            best_start = start
    else:
        current = 0
if best == 0:
    print("ALL LIT")
else:
    print(best, best_start)