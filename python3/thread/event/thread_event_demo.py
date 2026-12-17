"""
Event是线程间的开关/信号旗

- 内部是一个 bool 标志，初始是 False(未设置)
- wait(): 阻塞当前线程，直到标志变成True，或超时
- set(): 把标志设为 True，唤醒所有正在 wait 的线程
- clear(): 把标志设为False(之后wait又会阻塞)
"""
import logging
import threading
import time

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(threadName)s] %(message)s",
    datefmt="%H:%M:%S",
)


class ThreadEventDemo(object):
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.event = threading.Event()

    def consumer(self):
        logging.info("consumer wait...")
        begin = time.time()

        ok = self.event.wait()
        duration = time.time() - begin
        logging.info(f"consumer receive signal, ok={ok}, duration={duration}")

    def run_test(self):
        """
        1.event初始值是False,所以wait进来就得等
        2.wait()没有超时时间,所以返回的ok总是true
        3.event.set()设置为true后,多个wait的子现场都会被唤醒,此时t2不用等待就继续执行了
        ---
        10:34:32 [Thread-1 (consumer)] consumer wait...
        10:34:34 [Thread-2 (consumer)] consumer wait...
        10:34:34 [MainThread] main signal set
        10:34:34 [Thread-1 (consumer)] consumer receive signal, ok=True, duration=2.010213613510132
        10:34:34 [Thread-2 (consumer)] consumer receive signal, ok=True, duration=0.0
        10:34:34 [MainThread] main end
        """
        t = threading.Thread(target=self.consumer)
        t.start()

        time.sleep(2)

        t2 = threading.Thread(target=self.consumer)
        t2.start()

        logging.info("main signal set")
        self.event.set()

        t.join()
        t2.join()
        logging.info("main end")


if __name__ == '__main__':
    demo = ThreadEventDemo()
    demo.run_test()
