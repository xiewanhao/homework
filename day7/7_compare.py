with open("test.txt", "r", encoding="utf-8") as f1, open("copy_test.txt", "r", encoding="utf-8") as f2:
    lines1 = f1.readlines()
    lines2 = f2.readlines()

maxlen = max(len(lines1), len(lines2))
for i in range(maxlen):
    line1 = lines1[i].strip() if i < len(lines1) else "<空>"
    line2 = lines2[i].strip() if i < len(lines2) else "<空>"
    if line1 != line2:
        print(f"第 {i+1} 行不同：")
        print(f" test.txt：{line1}")
        print(f" copy_test.txt：{line2}\n")