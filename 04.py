# 列表去重
# original = [3,4,5,7,8,9,2,1,6]
# unique = []
# for item in original:
#      if item not in unique:
#          unique.append(item)
#          print(f"请重启：",item)




# 代码优化

original = [3, 1, 4, 1, 5, 9, 2, 6, 5]
seen = set()
unique = []
for item in original:
    if item not in seen:
        seen.add(item)
        unique.append(item)
print("去重后：", unique)