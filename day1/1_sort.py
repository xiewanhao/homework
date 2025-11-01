x = int(input("请输入第一个整数 x："))
y = int(input("请输入第二个整数 y："))
z = int(input("请输入第三个整数 z："))

nums = [x,y,z]
if nums[0] > nums[1]:
    nums[0], nums[1] = nums[1], nums[0]
if nums[0] > nums[2]:
    nums[0], nums[2] = nums[2], nums[0]
if nums[1] > nums[2]:
    nums[1], nums[2] = nums[2], nums[1]
    print("输出的结果", nums)