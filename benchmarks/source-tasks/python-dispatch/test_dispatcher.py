import unittest
from dispatcher import Dispatcher

class DispatchTests(unittest.TestCase):
    def setUp(self):
        self.queue = []
        self.calls = 0
        self.allow = True
        self.d = Dispatcher(self.post, self.refresh)

    def post(self, token):
        if not self.allow:
            return False
        self.queue.append(token)
        return True

    def refresh(self):
        self.calls += 1

    def test_deadlines(self):
        self.d.start(0, 144)
        self.assertEqual(self.d.next_due, 6944445)
        self.d.tick(6944444)
        self.assertEqual(self.queue, [])
        self.d.tick(21000000)
        self.assertEqual(len(self.queue), 1)
        self.assertEqual(self.d.next_due, 27777778)

    def test_coalesce_and_unique_delivery(self):
        self.d.start(0, 10)
        self.d.tick(100000000)
        self.d.tick(200000000)
        self.assertEqual(len(self.queue), 1)
        old = self.queue[0]
        self.d.deliver(old)
        self.d.tick(300000000)
        self.assertEqual(len(self.queue), 2)
        self.d.deliver(old)
        self.assertEqual(self.calls, 1)
        self.d.deliver(self.queue[1])
        self.d.deliver(self.queue[1])
        self.assertEqual(self.calls, 2)

    def test_failed_post(self):
        self.d.start(0, 10)
        self.allow = False
        self.d.tick(100000000)
        self.assertIsNone(self.d.pending)
        self.allow = True
        self.d.tick(200000000)
        self.assertEqual(len(self.queue), 1)

    def test_stop_restart(self):
        self.d.start(0, 10)
        self.d.tick(100000000)
        old = self.queue[0]
        self.d.stop()
        self.d.deliver(old)
        self.d.tick(200000000)
        self.d.start(200000000, 10)
        self.d.tick(300000000)
        self.d.deliver(old)
        self.assertEqual(self.calls, 0)
        self.d.deliver(self.queue[-1])
        self.assertEqual(self.calls, 1)

    def test_exception_cleanup(self):
        def fail():
            raise RuntimeError('synthetic')
        self.d.refresh = fail
        self.d.start(0, 10)
        self.d.tick(100000000)
        with self.assertRaises(RuntimeError):
            self.d.deliver(self.queue[0])
        self.assertIsNone(self.d.pending)
        self.d.tick(200000000)
        self.assertEqual(len(self.queue), 2)

    def test_reentry(self):
        self.d.start(0, 10)
        self.d.tick(100000000)
        old = self.queue[0]
        def reenter():
            self.calls += 1
            if self.calls == 1:
                self.d.tick(200000000)
                self.d.deliver(old)
        self.d.refresh = reenter
        self.d.deliver(old)
        self.assertEqual(self.calls, 1)
        self.assertEqual(len(self.queue), 1)
        self.d.tick(300000000)
        self.assertEqual(len(self.queue), 2)

    def test_restart_in_callback(self):
        self.d.start(0, 10)
        self.d.tick(100000000)
        def restart():
            self.d.stop()
            self.d.start(100000000, 10)
            self.d.tick(200000000)
        self.d.refresh = restart
        self.d.deliver(self.queue[0])
        self.assertEqual(len(self.queue), 2)
        self.assertEqual(self.d.pending, self.queue[1])

    def test_invalid_rate(self):
        self.d.start(0, 10)
        before = vars(self.d).copy()
        for rate in (0, -1, 1001, 2.5, True):
            with self.assertRaises(ValueError):
                self.d.start(10, rate)
            self.assertEqual(vars(self.d), before)

if __name__ == '__main__':
    unittest.main()
