> 编者注：Python 的基础锁 `threading.Lock` 不具有线程所有权，任何线程都可以释放已锁定的基础锁。`threading.RLock` 具有线程所有权，获得它的线程可以重复获取，也只有该线程能释放它。[Python 线程参考](https://docs.python.org/3/library/threading.html#lock-objects)
