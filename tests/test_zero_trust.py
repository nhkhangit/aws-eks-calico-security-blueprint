"""Unit tests for Zero-Trust EKS & Calico policy verification."""

from __future__ import annotations

import unittest

from scripts.verify_zero_trust import verify_all


class TestZeroTrustPolicies(unittest.TestCase):
    def test_zero_trust_policies_pass(self) -> None:
        res = verify_all()
        self.assertEqual(res["status"], "ZERO_TRUST_POLICIES_OK")
        self.assertGreaterEqual(res["panels"], 3)


if __name__ == "__main__":
    unittest.main()
