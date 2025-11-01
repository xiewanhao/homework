year = int(input("请输入年份："))
month = int(input("请输入月份："))
day = int(input("请输入日期："))

day_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    day_month[1] = 29

days = sum(day_month[:month - 1]) + day

print("这是该年的第 {} 天".format(days))
