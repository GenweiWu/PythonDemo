
## `threading.Thread` vs `multiprocessing.Process`

| 维度 | `threading.Thread`（线程） | `multiprocessing.Process`（进程） |
|---|---|---|
| 本质 | 同一进程内的执行流 | 独立的操作系统进程 |
| 内存 | **共享**同一份内存，修改变量互相可见 | 各自独立（fork 时复制一份/COW），改动互不影响 |
| GIL | **受 GIL 限制**：纯 Python 运算同一时刻只有一个线程能跑 | 每个进程一个 GIL，**可真正多核并行** |
| 创建开销 | 很小（毫秒级） | fork 较小（COW）；spawn 较慢（重新 import 解释器） |
| 通信 | 直接读写共享变量，配合 `Lock`/`Event`/`Queue` | 需显式 `Pipe`/`Queue`/`Manager`/`shared_memory`/socket |
| 数据传递 | 零拷贝，直接引用 | 要序列化（pickle）或共享内存 |
| 崩溃影响 | 未捕获异常只影响当前线程；但 C 扩展 segfault 会**带崩整个进程** | 子进程崩溃不影响父进程，父进程可发现并重启 |
| 资源/生命周期 | 随进程一起生灭，无法单独 kill 一个线程 | 可单独 stop/kill/recycle 一个进程，内存随之归还 |
| 适用场景 | I/O 密集、等待型：网络请求、gRPC 等待、日志、监控、流水线节点 | CPU 密集计算、独立任务、需要隔离和单独回收的场景 |



## 参考
- https://liaoxuefeng.com/books/python/process-thread/process/index.html
