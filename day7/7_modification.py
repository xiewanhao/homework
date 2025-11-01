with open("test.txt", "r", encoding="utf-8") as f:
    content = f.read()

new_content = "python\n" + content + "\npython"

with open("test.txt", "w", encoding="utf-8") as f:
    f.write(new_content)

print("已在文件头尾追加 'python'")