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
        # range(a,b) = [a,b)
        for i in range(1, 3 + 1):
            logging.info(f"[{i}] consumer wait...")
            begin = time.time()

            # wait(timeout)指定超时时间
            ok = self.event.wait(2)
            logging.info(f"consumer receive signal, ok={ok}, duration={time.time() - begin}")

    def run_test_with_timeout(self):
        """
        event.wait(timeout)阻塞当前线程,直到超时, 或标志被设置为True
        ---
        10:57:00 [Thread-1 (consumer)] [1] consumer wait...
        10:57:02 [Thread-1 (consumer)] consumer receive signal, ok=False, duration=2.009894609451294
        10:57:02 [Thread-1 (consumer)] [2] consumer wait...
        10:57:04 [Thread-1 (consumer)] consumer receive signal, ok=False, duration=2.000579595565796
        10:57:04 [Thread-1 (consumer)] [3] consumer wait...
        10:57:05 [MainThread] main signal set
        10:57:05 [Thread-1 (consumer)] consumer receive signal, ok=True, duration=1.001481294631958
        10:57:05 [MainThread] main end
        """
        t = threading.Thread(target=self.consumer)
        t.start()

        time.sleep(5)

        logging.info("main signal set")
        self.event.set()

        t.join()
        logging.info("main end")


if __name__ == '__main__':
    demo = ThreadEventDemo()
    demo.run_test_with_timeout()
