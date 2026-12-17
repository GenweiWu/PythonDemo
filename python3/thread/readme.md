

### :snowman: [Event是线程间的开关/信号旗](./event)

```
- 内部是一个 bool 标志，初始是 False(未设置)
- wait(): 阻塞当前线程，直到标志变成True，或超时
- set(): 把标志设为 True，唤醒所有正在 wait 的线程
- clear(): 把标志设为False(之后wait又会阻塞)
```
