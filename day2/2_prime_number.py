import math
count = 0
for n in range(101,200):
    is_prime = True
    for i in range(2 , int(math.sqrt(n))+1):
        if n % i == 0:
            is_prime = False
            break
    if is_prime:
        print(n, end = " ")
        count += 1
print("\n共有 {} 个素数".format(count))