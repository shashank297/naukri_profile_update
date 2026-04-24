from __future__ import annotations

from pathlib import Path


class LockAcquireError(RuntimeError):
    pass


def _portalocker_lock(lock_handle) -> None:
    import portalocker  # type: ignore

    portalocker.lock(lock_handle, portalocker.LOCK_EX | portalocker.LOCK_NB)


def _fcntl_lock(lock_handle) -> None:
    import fcntl

    fcntl.flock(lock_handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)


def acquire_single_instance_lock(lock_file: str):
    path = Path(lock_file)
    lock_handle = path.open("w")

    try:
        try:
            _portalocker_lock(lock_handle)
        except ModuleNotFoundError:
            _fcntl_lock(lock_handle)
        return lock_handle
    except Exception as exc:
        lock_handle.close()
        raise LockAcquireError(str(exc)) from exc
