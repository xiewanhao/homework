import os

folder = "test"

for filename in os.listdir(folder):
    old_path = os.path.join(folder, filename)

    new_filename = filename.replace("python", "class")
    new_path = os.path.join(folder, new_filename)
    if new_filename != filename:
        os.rename(old_path, new_path)
        print(f"重命名文件：{filename} → {new_filename}")
    else:
        new_path = old_path  

    with open(new_path, "r", encoding="utf-8") as f:
        content = f.read()

    if "python" in content:
        new_content = content.replace("python", "class")
        with open(new_path, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"已修改内容：{new_filename}")
