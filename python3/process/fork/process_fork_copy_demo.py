"""
进程fork创建子进程时,全局变量、类变量、实例变量都会复制一份,
且fork后变量修改对彼此不可见
"""
import multiprocessing as mp

GLOBAL_STR = "GLOBAL_STR"  # 全局变量


class ProcessForkCopyDemo:
    CLASS_STR = "CLASS_STR"  # 类变量

    def __init__(self):
        self.inst_str = "inst_str"  # 实例变量


def child(d: ProcessForkCopyDemo):
    global GLOBAL_STR

    print("[child] - before", GLOBAL_STR, ProcessForkCopyDemo.CLASS_STR, d.inst_str)

    GLOBAL_STR = "child/GLOBAL_STR"
    ProcessForkCopyDemo.CLASS_STR = "child/CLASS_STR"
    d.inst_str = "child/inst_str"

    print("[child] - after", GLOBAL_STR, ProcessForkCopyDemo.CLASS_STR, d.inst_str)


if __name__ == '__main__':
    """
    1.子进程是 fork 那一刻的内存快照，父进程之前的修改它都继承了
    2.子进程对全局变量 GLOBAL_STR、类变量 CLASS_STR、实例变量 inst_str 的修改对父进程完全不可见
    ---
    [parent] - init GLOBAL_STR CLASS_STR inst_str
    [parent] - before parent/GLOBAL_STR parent/CLASS_STR parent/inst_str
    [child] - before parent/GLOBAL_STR parent/CLASS_STR parent/inst_str
    [child] - after child/GLOBAL_STR child/CLASS_STR child/inst_str
    [parent] - after parent/GLOBAL_STR parent/CLASS_STR parent/inst_str
    """
    d = ProcessForkCopyDemo()
    print("[parent] - init", GLOBAL_STR, ProcessForkCopyDemo.CLASS_STR, d.inst_str)

    GLOBAL_STR = "parent/GLOBAL_STR"
    ProcessForkCopyDemo.CLASS_STR = "parent/CLASS_STR"
    d.inst_str = "parent/inst_str"
    print("[parent] - before", GLOBAL_STR, ProcessForkCopyDemo.CLASS_STR, d.inst_str)

    p = mp.get_context("fork").Process(target=child, args=(d,))
    p.start()
    p.join()

    print("[parent] - after", GLOBAL_STR, ProcessForkCopyDemo.CLASS_STR, d.inst_str)
