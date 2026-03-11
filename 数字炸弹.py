# 引入python内置的随机数模块，为生产数字炸弹提供random>randint()函数
import random

# 函数定义语句
# def函数名()  将游戏逻辑、乘法表逻辑封装成独立函数，代码模块化，可重复使用 比如结束之后只需要重新调用就可重新玩 调用number_bomb_game（）即可
def number_bomb_game():
    """数字炸弹游戏主函数 - 确保所有交互正常显示"""
    # 欢迎语与游戏规则
    print("=" * 40)
    print("🎮 数字炸弹游戏 V1.0 🎮")
    print("规则：")
    print("1. 系统随机生成指定范围的数字作为炸弹")
    print("2. 猜测后会提示「太大」「太小」，猜对则游戏结束")
    print("3. 游戏结束会统计你的猜测次数")
    print("=" * 40)

    # ------------ 难度选择（核心修复：确保输入框显示）------------
    print("\n📌 游戏难度选择：")
    print("1 → 简单模式 (数字范围：1-100)")
    print("2 → 中等模式 (数字范围：1-200)")
    print("3 → 困难模式 (数字范围：1-500)")
    print("4 → 自定义数字范围")

    # 强制等待用户输入，确保输入框显示
    difficulty = ""
    while difficulty not in ["1", "2", "3", "4"]:
        # 明确的输入提示，确保用户看到输入框
        difficulty = input("\n👉 请输入难度编号（只能选1/2/3/4）：").strip()
        if difficulty not in ["1", "2", "3", "4"]:
            print("❌ 输入错误！只能输入 1、2、3、4 中的一个")

    # 根据难度设置数字范围
    min_num, max_num = 1, 100
    if difficulty == "1":
        min_num, max_num = 1, 100
    elif difficulty == "2":
        min_num, max_num = 1, 200
    elif difficulty == "3":
        min_num, max_num = 1, 500
    elif difficulty == "4":
        # 自定义范围（增加简单校验）
        print("\n🔧 自定义数字范围：")
        while True:
            try:
                min_num = int(input("请输入最小值：").strip())
                max_num = int(input("请输入最大值：").strip())
                if min_num < max_num:
                    break
                else:
                    print(f"❌ 最小值 {min_num} 必须小于最大值 {max_num}！重新输入")
            except ValueError:
                print("❌ 只能输入数字！重新输入")

    # 生成炸弹数字
    bomb_num = random.randint(min_num, max_num)
    guess_count = 0
    current_min, current_max = min_num, max_num

    # 游戏开始提示
    print(f"\n✅ 游戏开始！炸弹数字在 [{current_min}, {current_max}] 之间")
    print("💡 提示：输入 'q' 可随时退出游戏\n")

    # 游戏主循环
    while True:
        # 获取用户猜测
        guess_input = input(f"🔍 请猜数字（当前范围：{current_min} - {current_max}）：").strip()

        # 退出游戏
        if guess_input.lower() == "q":
            print(f"\n👋 游戏退出！炸弹数字是：{bomb_num}")
            break

        # 校验是否为数字
        try:
            guess_num = int(guess_input)
        except ValueError:
            print("❌ 输入错误！请输入数字（或输入q退出）\n")
            continue

        # 校验范围
        if guess_num < min_num or guess_num > max_num:
            print(f"⚠️  数字超出范围！请输入 {min_num} - {max_num} 之间的数\n")
            continue

        # 统计次数
        guess_count += 1

        # 逻辑判断
        if guess_num > bomb_num:
            print("🔺 太大了！\n")
            current_max = guess_num  # 更新上边界
        elif guess_num < bomb_num:
            print("🔻 太小了！\n")
            current_min = guess_num  # 更新下边界
        else:
            # 猜对了
            print(f"\n💥 炸了！你猜对了数字炸弹：{bomb_num}")
            print(f"🎉 你总共猜测了 {guess_count} 次！")

            # 重新游戏
            play_again = input("\n是否重新开始游戏？(y/n)：").strip().lower()
            if play_again == "y":
                number_bomb_game()
            else:
                print("\n👋 游戏结束！感谢游玩～")
            break


# 九九乘法表
def multiplication_table():
    """美观的九九乘法表"""
    print("\n" + "=" * 40)
    print("📚 九九乘法表 📚")
    print("=" * 40)
    for i in range(1, 10):
        line = ""
        for j in range(1, i + 1):
            line += f"{j}×{i}={i * j:<4}"
        print(line)

# 程序入口判断语句
# 确保只有直接运行该脚本时，才执行主菜单逻辑；如果该脚本被其他文件导入，主菜单不会自动运行
# 主菜单
if __name__ == "__main__":
    # 无限循环语句  让主菜单一直显示，直到用户选择 3 并执行break退出
    while True:
        print("\n" + "=" * 40)
        print("📝 功能菜单 📝")
        print("1. 玩数字炸弹游戏")
        print("2. 查看九九乘法表")
        print("3. 退出程序")
        # 字符串乘法 + 打印语句 生成 40 个等号组成的分隔线，让界面更美观、分层清晰
        print("=" * 40)

        # 菜单选择
        choice = input("👉 请选择功能（1/2/3）：").strip() # 去除用户输入内容的首尾空格（比如用户输入1会变成1），避免因空格导致判断错误
        if choice == "1":
            number_bomb_game()
        elif choice == "2":
            multiplication_table()
        elif choice == "3":
            print("\n👋 程序已退出！")
            # 循环终止语句 当用户选 3 时，跳出while True循环，结束程序
            break
        else:
            print("❌ 输入错误！只能选1、2、3\n")