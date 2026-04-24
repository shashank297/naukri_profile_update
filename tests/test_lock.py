import unittest
from pathlib import Path

from utils.lock import LockAcquireError, acquire_single_instance_lock


class LockTests(unittest.TestCase):
    def test_single_instance_lock_blocks_second_acquire(self):
        lock_path = "test_runtime.lock"

        lock1 = acquire_single_instance_lock(lock_path)
        self.addCleanup(lock1.close)
        self.addCleanup(lambda: Path(lock_path).unlink(missing_ok=True))

        with self.assertRaises(LockAcquireError):
            acquire_single_instance_lock(lock_path)


if __name__ == "__main__":
    unittest.main()
