list = [1,3,5,7,9]
num = int(input("请输入一个数字："))

for i in range(len(list)):
    if num < list[i]:
        list.insert(i, num)
        break
else:
    list.append(num)
print("插入后的列表：",list)