# # 输出斐波那契数列的前n项
#
# def fib(n):
#     if n <= 1:
#         return n
#     else:
#         return fib(n-1) + fib(n-2)
#
# n = int(f"请输入项数:")
# for i in range(n):
#     print(fib(i),end="\t")



#优化代码
n = int(input("请输入项数："))
a , b = 0, 1
for _ in range(n):
    print(a, end="\t")
    a , b = b , a + b