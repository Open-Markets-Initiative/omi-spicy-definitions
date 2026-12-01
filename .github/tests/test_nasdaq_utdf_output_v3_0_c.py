# Generated Spicy definition tests: spicy-driver parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import payloads

SPICY_DRIVER = os.environ.get("SPICY_DRIVER", "spicy-driver")


class NasdaqUtdfOutputV30CTests(unittest.TestCase):

    def test_auctioncollarmessage(self):
        module = "nasdaq/utdf/output/nasdaq_utdf_output_v3_0_c.spicy"
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/AuctionCollarMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_crosssrotradingactionmessage(self):
        module = "nasdaq/utdf/output/nasdaq_utdf_output_v3_0_c.spicy"
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/CrossSroTradingActionMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_fractionalasoftrademessage(self):
        module = "nasdaq/utdf/output/nasdaq_utdf_output_v3_0_c.spicy"
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/FractionalAsOfTradeMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_fractionaltradecancelerrormessage(self):
        module = "nasdaq/utdf/output/nasdaq_utdf_output_v3_0_c.spicy"
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/FractionalTradeCancelErrorMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_fractionaltradereportmessagelongformmessage(self):
        module = "nasdaq/utdf/output/nasdaq_utdf_output_v3_0_c.spicy"
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/FractionalTradeReportMessageLongFormMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_fractionaltradereportmessageshortformmessage(self):
        module = "nasdaq/utdf/output/nasdaq_utdf_output_v3_0_c.spicy"
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/FractionalTradeReportMessageShortFormMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_limituplimitdownpricebandmessage(self):
        module = "nasdaq/utdf/output/nasdaq_utdf_output_v3_0_c.spicy"
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/LimitUpLimitDownPriceBandMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_marketsessionopenmessage(self):
        module = "nasdaq/utdf/output/nasdaq_utdf_output_v3_0_c.spicy"
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/MarketSessionOpenMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_regshoshortsalepricetestrestrictedindicatormessage(self):
        module = "nasdaq/utdf/output/nasdaq_utdf_output_v3_0_c.spicy"
        for payload in payloads.of("omi-data-packets/Nasdaq/Utdf.Output.Utp.v3.0.c/RegShoShortSalePriceTestRestrictedIndicatorMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())


if __name__ == "__main__":
    unittest.main()
