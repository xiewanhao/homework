height = 100
total = 0

for i in range(1,11):
    total += height
    height = height / 2
    if i < 10:
        total += height

print("第10次落地时共经过：{} 米".format(total))
print("第10次反弹高度为：{} 米".format(height))