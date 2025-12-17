# A.-Legs
t = int(input())
for _ in range(t):
	n = int(input())
	if n % 2 == 0 and n % 4 != 0:
		print((n + 2) // 4)
	else:
		print(n // 4)
