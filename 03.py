# 打印乘法表
# for i in range(1, 10):
#     for j in range(1, 10):
#         print(f"{i}*{j}={i*j}")
#     print()




# 代码优化 格式整齐
for i in range(1, 10):
    for j in range(1, i+1):
        print(f"{i}*{j}={i*j}", end="\t")
    print()