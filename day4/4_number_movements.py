list = [1,2,3,4,5,6,7]

num = int(input("请输入要右移的位数："))

for i in range(num):
    list.insert(0, list.pop())
print("右移后的列表：", list)