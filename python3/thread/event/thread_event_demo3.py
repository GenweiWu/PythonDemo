import logging
import random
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
        self.text = None

    def consumer(self, need_clear=False):
        # range(a,b) = [a,b)
        for i in range(1, 3 + 1):
            logging.info(f"[{i}] consumer wait...")
            if need_clear:
                self.event.clear()
            begin = time.time()

            # wait(timeout)指定超时时间
            ok = self.event.wait(2)
            text = self.text
            logging.info(f"[{i}] consumer receive signal:{text}, ok={ok}, duration={time.time() - begin}")

    def producer(self):
        for i in range(1, 6 + 1):
            logging.info(f"[{i}] producer begin...")
            time.sleep(1)

            self.text = random.randint(1, 100)
            self.event.set()
            logging.info(f"[{i}] producer end:{self.text}")

    def _run_test(self, need_clear=False):
        logging.info("main begin")
        consumer_thread = threading.Thread(target=self.consumer, args=(need_clear,))
        consumer_thread.start()

        producer_thread = threading.Thread(target=self.producer)
        producer_thread.start()

        consumer_thread.join()
        producer_thread.join()
        logging.info("main end")

    def run_test_without_clear(self):
        """
        生产者一直在生产,但是消费者一直消费的之前生产的;
        因为 event.set() 后一直没event.clear() 重置
        --
        14:05:17 [MainThread] main begin
        14:05:17 [Thread-1 (consumer)] [1] consumer wait...
        14:05:17 [Thread-2 (producer)] [1] producer begin...
        14:05:18 [Thread-2 (producer)] [1] producer end:7
        14:05:18 [Thread-1 (consumer)] [1] consumer receive signal:7, ok=True, duration=1.0018219947814941
        14:05:18 [Thread-2 (producer)] [2] producer begin...
        14:05:18 [Thread-1 (consumer)] [2] consumer wait...
        14:05:18 [Thread-1 (consumer)] [2] consumer receive signal:7, ok=True, duration=0.0
        14:05:18 [Thread-1 (consumer)] [3] consumer wait...
        14:05:18 [Thread-1 (consumer)] [3] consumer receive signal:7, ok=True, duration=0.0
        14:05:19 [Thread-2 (producer)] [2] producer end:77
        14:05:19 [Thread-2 (producer)] [3] producer begin...
        14:05:20 [Thread-2 (producer)] [3] producer end:81
        14:05:20 [Thread-2 (producer)] [4] producer begin...
        14:05:21 [Thread-2 (producer)] [4] producer end:49
        14:05:21 [Thread-2 (producer)] [5] producer begin...
        14:05:22 [Thread-2 (producer)] [5] producer end:66
        14:05:22 [Thread-2 (producer)] [6] producer begin...
        14:05:23 [Thread-2 (producer)] [6] producer end:19
        14:05:23 [MainThread] main end
        """
        self._run_test()

    def run_test_with_clear(self):
        """
        生产者在生产,消费者消费的【最近】生产的;
        因为 event.set() 后一直有event.clear() 重置
        --
        14:06:50 [MainThread] main begin
        14:06:50 [Thread-1 (consumer)] [1] consumer wait...
        14:06:50 [Thread-2 (producer)] [1] producer begin...
        14:06:51 [Thread-2 (producer)] [1] producer end:38
        14:06:51 [Thread-1 (consumer)] [1] consumer receive signal:38, ok=True, duration=1.0028605461120605
        14:06:51 [Thread-2 (producer)] [2] producer begin...
        14:06:51 [Thread-1 (consumer)] [2] consumer wait...
        14:06:52 [Thread-2 (producer)] [2] producer end:51
        14:06:52 [Thread-2 (producer)] [3] producer begin...
        14:06:52 [Thread-1 (consumer)] [2] consumer receive signal:51, ok=True, duration=1.0027117729187012
        14:06:52 [Thread-1 (consumer)] [3] consumer wait...
        14:06:53 [Thread-2 (producer)] [3] producer end:60
        14:06:53 [Thread-1 (consumer)] [3] consumer receive signal:60, ok=True, duration=1.0005619525909424
        14:06:53 [Thread-2 (producer)] [4] producer begin...
        14:06:54 [Thread-2 (producer)] [4] producer end:31
        14:06:54 [Thread-2 (producer)] [5] producer begin...
        14:06:55 [Thread-2 (producer)] [5] producer end:16
        14:06:55 [Thread-2 (producer)] [6] producer begin...
        14:06:56 [Thread-2 (producer)] [6] producer end:50
        14:06:56 [MainThread] main end
        """
        self._run_test(need_clear=True)


if __name__ == '__main__':
    demo = ThreadEventDemo()
    # demo.run_test_without_clear()
    demo.run_test_with_clear()
