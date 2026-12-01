# Generated Spicy definition tests: spicy-driver parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import payloads

SPICY_DRIVER = os.environ.get("SPICY_DRIVER", "spicy-driver")


class SiacCqsOutputV211BTests(unittest.TestCase):

    def test_auctionstatusmessage(self):
        module = "siac/cqs/output/siac_cqs_output_v2_11_b.spicy"
        for payload in payloads.of("omi-data-packets/Siac/Cqs.Output.Cta.v2.11.b/AuctionStatusMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_lineintegritymessage(self):
        module = "siac/cqs/output/siac_cqs_output_v2_11_b.spicy"
        for payload in payloads.of("omi-data-packets/Siac/Cqs.Output.Cta.v2.11.b/LineIntegrityMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_oddlotlongquotemessage(self):
        module = "siac/cqs/output/siac_cqs_output_v2_11_b.spicy"
        for payload in payloads.of("omi-data-packets/Siac/Cqs.Output.Cta.v2.11.b/OddLotLongQuoteMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_oddlotshortquotemessage(self):
        module = "siac/cqs/output/siac_cqs_output_v2_11_b.spicy"
        for payload in payloads.of("omi-data-packets/Siac/Cqs.Output.Cta.v2.11.b/OddLotShortQuoteMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_roundlotlongquotemessage(self):
        module = "siac/cqs/output/siac_cqs_output_v2_11_b.spicy"
        for payload in payloads.of("omi-data-packets/Siac/Cqs.Output.Cta.v2.11.b/RoundLotLongQuoteMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())


if __name__ == "__main__":
    unittest.main()
