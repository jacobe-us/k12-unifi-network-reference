import unittest
from check_example import assess


class PilotTests(unittest.TestCase):
    def setUp(self):
        self.rows = {
            'staff': dict(discovery='allow', casting='allow'),
            'student': dict(discovery='deny', casting='deny'),
            'guest': dict(discovery='deny', casting='deny'),
        }
        self.data = dict(observed=self.rows, decision='proceed')

    def test_all_results_match(self):
        self.assertEqual(assess(self.data), 'proceed')

    def test_either_step_can_stop_the_pilot(self):
        for role, row in self.rows.items():
            for step, original in row.items():
                for value in ('unknown', 'deny' if original == 'allow' else 'allow'):
                    with self.subTest(role=role, step=step, value=value):
                        row[step] = value
                        self.data['decision'] = 'proceed'
                        with self.assertRaises(ValueError):
                            assess(self.data)
                        self.data['decision'] = 'stop'
                        self.assertEqual(assess(self.data), 'stop')
                        row[step] = original

    def test_missing_role(self):
        del self.rows['guest']
        with self.assertRaises(ValueError):
            assess(self.data)

    def test_missing_session(self):
        del self.rows['staff']['casting']
        with self.assertRaises(ValueError):
            assess(self.data)

    def test_bad_values(self):
        for value in ('Allow', [], None):
            self.rows['staff']['casting'] = value
            with self.assertRaises(ValueError):
                assess(self.data)


if __name__ == '__main__':
    unittest.main()
