import random
import string

i = int(input("输入生成的行数"))

with open("test.txt", "w", encoding="utf-8") as f:
    for _ in range(i):
        line = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
        f.write(line + "\n")

with open("test.txt", "r", encoding="utf-8") as src, open("copy_test.txt", "w", encoding="utf-8") as dst:
    for line in src:
        dst.write(line)

print("文件已复制为 copy_test.txt")