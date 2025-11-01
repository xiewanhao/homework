import os
import random
import string

i = int(input("请输入要创建的文件数量 i："))
j = int(input("请输入每个文件的行数 j："))

folder = "test"
if not os.path.exists(folder):
    os.mkdir(folder)
    print("已创建文件夹：", folder)
else:
    print("文件夹已存在：", folder)

for num in range(1, i + 1):
    filename = f"file{num}.txt"
    filepath = os.path.join(folder, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        for _ in range(j):
            line = ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(10))
            f.write(line + "\n")

print(f"已在 {folder}/ 下创建 {i} 个文件，每个文件 {j} 行随机字符。")

for filename in os.listdir(folder):
    old_path = os.path.join(folder, filename)
    new_name = filename.replace(".txt", "-python.txt")
    new_path = os.path.join(folder, new_name)

    os.rename(old_path, new_path)

    with open(new_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    with open(new_path, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line.strip() + "-python\n")

print("已在所有文件名和每一行内容后添加 '-python'。")
