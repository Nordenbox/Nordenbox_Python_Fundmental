import psutil
import time

def monitor_memory():
    """显示系统内存的实时余量（MB）。"""
    mem = psutil.virtual_memory()
    available_mb = mem.available / (1024 * 1024)  # Convert bytes to MB
    print(f"可用内存: {available_mb:.2f} MB")

def consume_memory(initial_memory, target_fraction):
    """逐步消耗系统内存，直到达到目标状态。"""
    total_memory = psutil.virtual_memory().total / (1024 * 1024)  # Total memory in MB
    target_memory = total_memory * target_fraction

    allocated_list = [] # 用于存储分配的内存块，以便稍后释放
    
    while psutil.virtual_memory().available > target_memory:
        monitor_memory()
        try:
            # 分配 10MB 的内存块 (使用列表模拟)
            block_size = 10 * 1024 * 1024  # 10 MB
            block = [0] * block_size # 创建一个包含大量元素的列表
            allocated_list.append(block)

        except MemoryError:
            print("内存分配失败！")
            break
        time.sleep(0.5)  # 每隔一段时间分配一次，以便观察变化

    print(f"达到目标状态：可用内存约为原始内存的 {target_fraction * 100:.2f}%。开始释放内存...")

    # 释放所有已分配的内存
    for block in allocated_list:
        block = None  # 将列表设置为 None，让垃圾回收器处理
        monitor_memory()
        time.sleep(0.5)

    print("程序结束。")


if __name__ == "__main__":
    initial_memory = psutil.virtual_memory().total / (1024 * 1024) # 获取初始内存大小（MB）
    target_fraction = 0.05  # 将内存消耗到原始内存的五分之一

    consume_memory(initial_memory, target_fraction)
