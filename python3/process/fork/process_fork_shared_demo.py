import multiprocessing as mp


def child(_shared_int, _shared_list, _shared_dict):
    print(f"[child] before:{_shared_int.value}, {_shared_list}, {_shared_dict}")

    with _shared_int.get_lock():
        _shared_int.value += 1
    _shared_list.append("child")
    _shared_dict["child"] = "dave_child"

    print(f"[child] after:{_shared_int.value}, {_shared_list}, {_shared_dict}")


if __name__ == '__main__':
    """
    共享对象的修改,对父进程和子进程都是可见的
    ---
    [parent] - before:0, ['init'], {'init': 'dave_init'}
    [child] before:0, ['init'], {'init': 'dave_init'}
    [child] after:1, ['init', 'child'], {'init': 'dave_init', 'child': 'dave_child'}
    [parent] - after:1, ['init', 'child'], {'init': 'dave_init', 'child': 'dave_child'}
    """
    shared_int = mp.Value("i", 0)
    with mp.Manager() as manager:
        shared_list = manager.list(["init"])
        shared_dict = manager.dict({"init": "dave_init"})

        print(f"[parent] - before:{shared_int.value}, {shared_list}, {shared_dict}")

        p = mp.get_context("fork").Process(
            target=child, args=(shared_int, shared_list, shared_dict)
        )
        p.start()
        p.join()

        print(f"[parent] - after:{shared_int.value}, {shared_list}, {shared_dict}")
