# Generated Spicy definition tests: spicy-driver parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import payloads

SPICY_DRIVER = os.environ.get("SPICY_DRIVER", "spicy-driver")


class TseequitiesTostnetV195Tests(unittest.TestCase):

    def test_controlmessage(self):
        module = "jpx/tseequities/tostnet/tseequities_tostnet_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.ToSTNeT.Flex.v19.5/ControlMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_tostnetbyissueinformationmessage(self):
        module = "jpx/tseequities/tostnet/tseequities_tostnet_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.ToSTNeT.Flex.v19.5/ToSTNeTByIssueInformationMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())


if __name__ == "__main__":
    unittest.main()
