#!/usr/bin/env python3
"""Run every test module with the standard library, printing a summary.

    python3 tests/run_tests.py
"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

loader = unittest.TestLoader()
suite = loader.discover(HERE, pattern="test_*.py")
result = unittest.TextTestRunner(verbosity=2).run(suite)
print("\nSUMMARY run=%d failures=%d errors=%d skipped=%d"
      % (result.testsRun, len(result.failures), len(result.errors), len(result.skipped)))
sys.exit(0 if result.wasSuccessful() else 1)
