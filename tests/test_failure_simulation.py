import unittest


class TestFailureSimulation(unittest.TestCase):
    """Controlled CI failure simulation."""

    def test_intentional_failure(self):
        self.assertEqual(
            1,
            2,
            "Intentional failure for CI security gate validation",
        )


if __name__ == "__main__":
    unittest.main()
