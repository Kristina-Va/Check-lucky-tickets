abcd = int(input())
a = abcd // 1000
b = (abcd // 100) % 10
c = (abcd // 10) % 10
d = abcd % 10
first_sym = a + b
second_sym = c + d
if first_sym == second_sym:
    print("Счастливый")
else:
    print("Обычный")
