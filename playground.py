import time


def is_prime(x: int) -> bool:
    if x < 2:
        return False
    if x in (2, 3):
        return True
    if x % 2 == 0 or x % 3 == 0:
        return False
    # 步长为 6 的素数快速判定
    i = 5
    while i * i <= x:
        if x % i == 0 or x % (i + 2) == 0:
            return False
        i += 6
    return True


n = 4
step = 1
start_time = time.time()
report_interval = 150000  # 每验证 15 万个偶数打一次卡

print("开始无上限搜索哥德巴赫猜想反例 (按 Ctrl+C 可手动终止)...")

while True:
    find = False
    for a in range(2, n // 2 + 1):
        b = n - a
        if is_prime(a) and is_prime(b):
            find = True
            break

    # 命中反例，触发停机
    if not find:
        print(f"\n【轰动性突破】找到哥德巴赫猜想的反例: n = {n}")
        break

    # 阶段性输出进度
    if step % report_interval == 0:
        elapsed = time.time() - start_time
        print(
            f"已验证至 n = {n:<10} | 总步数: {step:<10} | 耗时: {elapsed:.2f}s"
        )

    n += 2
    step += 1