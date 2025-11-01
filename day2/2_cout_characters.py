s = input("请输入一个字符串")

letters = 0
spaces = 0
digits = 0
others = 0

for c in s:
    if c.isalpha():
        letters += 1
    elif c.isspace():
        spaces += 1
    elif c.isdigit():
        digits += 1
    else:
        others += 1
print("字母：{} 个，空格：{} 个，数字：{} 个，其他：{} 个".format(letters, spaces, digits, others))
