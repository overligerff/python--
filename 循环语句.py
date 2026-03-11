import random
target = random.randint(1, 100)
while True:
    guess = int(input("猜1-100之间的数字："))
    if guess > target:
        print("太大了！")
    elif guess < target:
        print("太小了！")
    else:
        print("猜对了！")
        break

# 2. 九九乘法表
for i in range(1, 10):
    for j in range(1, i+1):
        print(f"{j}×{i}={i*j}", end="\t")
    print()