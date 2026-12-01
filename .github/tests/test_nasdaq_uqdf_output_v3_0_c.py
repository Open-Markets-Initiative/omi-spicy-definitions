# Generated Spicy definition tests: spicy-driver parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import payloads

SPICY_DRIVER = os.environ.get("SPICY_DRIVER", "spicy-driver")


class NasdaqUqdfOutputV30CTests(unittest.TestCase):

    def test_combinedquotemessagelongformmessage(self):
        module = "nasdaq/uqdf/output/nasdaq_uqdf_output_v3_0_c.spicy"
        for payload in payloads.of("omi-data-packets/Nasdaq/Uqdf.Output.Utp.v3.0.c/CombinedQuoteMessageLongFormMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_combinedquotemessageshortformmessage(self):
        module = "nasdaq/uqdf/output/nasdaq_uqdf_output_v3_0_c.spicy"
        for payload in payloads.of("omi-data-packets/Nasdaq/Uqdf.Output.Utp.v3.0.c/CombinedQuoteMessageShortFormMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_limituplimitdownpricebandmessage(self):
        module = "nasdaq/uqdf/output/nasdaq_uqdf_output_v3_0_c.spicy"
        for payload in payloads.of("omi-data-packets/Nasdaq/Uqdf.Output.Utp.v3.0.c/LimitUpLimitDownPriceBandMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_marketsessionopenmessage(self):
        module = "nasdaq/uqdf/output/nasdaq_uqdf_output_v3_0_c.spicy"
        for payload in payloads.of("omi-data-packets/Nasdaq/Uqdf.Output.Utp.v3.0.c/MarketSessionOpenMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_oddlotquotemessageshortformmessage(self):
        module = "nasdaq/uqdf/output/nasdaq_uqdf_output_v3_0_c.spicy"
        for payload in payloads.of("omi-data-packets/Nasdaq/Uqdf.Output.Utp.v3.0.c/OddLotQuoteMessageShortFormMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_regshoshortsalepricetestrestrictedindicatormessage(self):
        module = "nasdaq/uqdf/output/nasdaq_uqdf_output_v3_0_c.spicy"
        for payload in payloads.of("omi-data-packets/Nasdaq/Uqdf.Output.Utp.v3.0.c/RegShoShortSalePriceTestRestrictedIndicatorMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())


if __name__ == "__main__":
    unittest.main()
