a = input("请输入一个数字a：")
n = int(input("请输入一个项数n:"))

s = 0
t = ""

for i in range(n):
    t += a
    s += int(t)

print("数列和为：", s)