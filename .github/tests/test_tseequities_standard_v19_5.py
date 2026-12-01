# Generated Spicy definition tests: spicy-driver parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import payloads

SPICY_DRIVER = os.environ.get("SPICY_DRIVER", "spicy-driver")


class TseequitiesStandardV195Tests(unittest.TestCase):

    def test_controlmessage(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/ControlMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_marketordermessage(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/MarketOrderMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_openhighlowandcurrentpricemessage(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/OpenHighLowAndCurrentPriceMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_overundermessage(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/OverUnderMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_quote10message(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote10Message.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_quote1message(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote1Message.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_quote2message(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote2Message.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_quote3message(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote3Message.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_quote4message(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote4Message.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_quote5message(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote5Message.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_quote6message(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote6Message.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_quote7message(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote7Message.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_quote8message(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote8Message.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_quote9message(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/Quote9Message.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_statusinformationmessage(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/StatusInformationMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_tradingvolumemessage(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/TradingVolumeMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_turnovermessage(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/TurnoverMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_updatenomessage(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/UpdateNoMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_vwapmessage(self):
        module = "jpx/tseequities/standard/tseequities_standard_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.Standard.Flex.v19.5/VwapMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())


if __name__ == "__main__":
    unittest.main()
