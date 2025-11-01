import random
import csv
import statistics

with open("data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    for _ in range(10):
        row = [random.randint(1, 100) for _ in range(3)]
        writer.writerow(row)

col2 = []
with open("data.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        col2.append(int(row[1]))

if len(row) >= 2 and row[1].strip() != "":
    try:
        col2.append(int(row[1]))
    except ValueError:
        pass

print("第二列数据：", col2)
print("最大值：", max(col2))
print("最小值：", min(col2))
print("平均值：", round(sum(col2)/len(col2), 2))
print("中位数：", statistics.median(col2))


