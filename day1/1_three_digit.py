count = 0;

for i in [1,2,3,4]:
    for j in [1,2,3,4]:
        for k in [1,2,3,4]:
            if i != j and j != k and i != k:
                nums = 100 * i + 10 * j + k
                print(nums)
                count += 1

print ("共有{}个不同的三位数".format(count))
