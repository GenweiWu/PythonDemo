"""
进程fork创建子进程时,全局变量、类变量、实例变量(改为可变对象list)也会复制一份,
且fork后对可变对象的原地修改对彼此不可见
"""
import multiprocessing as mp

GLOBAL_LIST = ["GLOBAL_LIST"]  # 全局变量


class ProcessForkCopyDemo:
    CLASS_LIST = ["CLASS_LIST"]  # 类变量

    def __init__(self):
        self.inst_list = ["inst_list"]  # 实例变量


def child(d: ProcessForkCopyDemo):
    global GLOBAL_LIST

    print("[child] - before", GLOBAL_LIST, ProcessForkCopyDemo.CLASS_LIST, d.inst_list)

    GLOBAL_LIST.append("child/GLOBAL_LIST")
    ProcessForkCopyDemo.CLASS_LIST.append("child/CLASS_LIST")
    d.inst_list.append("child/inst_list")

    print("[child] - after", GLOBAL_LIST, ProcessForkCopyDemo.CLASS_LIST, d.inst_list)


if __name__ == '__main__':
    """
    [parent] - init   ['GLOBAL_LIST'] ['CLASS_LIST'] ['inst_list']
    [parent] - before ['GLOBAL_LIST', 'parent/GLOBAL_LIST'] ['CLASS_LIST', 'parent/CLASS_LIST'] ['inst_list', 'parent/inst_list']
    [child]  - before ['GLOBAL_LIST', 'parent/GLOBAL_LIST'] ['CLASS_LIST', 'parent/CLASS_LIST'] ['inst_list', 'parent/inst_list']
    [child]  - after  ['GLOBAL_LIST', 'parent/GLOBAL_LIST', 'child/GLOBAL_LIST'] ['CLASS_LIST', 'parent/CLASS_LIST', 'child/CLASS_LIST'] ['inst_list', 'parent/inst_list', 'child/inst_list']
    [parent] - after ['GLOBAL_LIST', 'parent/GLOBAL_LIST'] ['CLASS_LIST', 'parent/CLASS_LIST'] ['inst_list', 'parent/inst_list']
    """
    d = ProcessForkCopyDemo()
    print("[parent] - init", GLOBAL_LIST, ProcessForkCopyDemo.CLASS_LIST, d.inst_list)

    GLOBAL_LIST.append("parent/GLOBAL_LIST")
    ProcessForkCopyDemo.CLASS_LIST.append("parent/CLASS_LIST")
    d.inst_list.append("parent/inst_list")
    print("[parent] - before", GLOBAL_LIST, ProcessForkCopyDemo.CLASS_LIST, d.inst_list)

    p = mp.get_context("fork").Process(target=child, args=(d,))
    p.start()
    p.join()

    print("[parent] - after", GLOBAL_LIST, ProcessForkCopyDemo.CLASS_LIST, d.inst_list)
