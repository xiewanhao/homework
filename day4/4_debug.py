if __name__ == "__main__":
    nums = list(range(1000))   #list = list(range(1000))
    for idx in range(len(nums)-1,-1,-1):
        if nums[idx] % 2 == 1:
            nums.pop(idx)

    #for idx in range(len(list)):
    #if list[idx] % 2 == 1:
    #list.pop(idx)
    print(nums)
