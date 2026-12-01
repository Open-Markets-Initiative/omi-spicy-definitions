# Generated Spicy definition tests: spicy-driver parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import payloads

SPICY_DRIVER = os.environ.get("SPICY_DRIVER", "spicy-driver")


class TseequitiesIndexstatisticsV195Tests(unittest.TestCase):

    def test_controlmessage(self):
        module = "jpx/tseequities/indexstatistics/tseequities_indexstatistics_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/ControlMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_estimatedtotaltradingvolumemessage(self):
        module = "jpx/tseequities/indexstatistics/tseequities_indexstatistics_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/EstimatedTotalTradingVolumeMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_estimatedtotalturnovermessage(self):
        module = "jpx/tseequities/indexstatistics/tseequities_indexstatistics_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/EstimatedTotalTurnoverMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_indexopenhighlowandclosingpricesmessage(self):
        module = "jpx/tseequities/indexstatistics/tseequities_indexstatistics_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/IndexOpenHighLowAndClosingPricesMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_japaneseyencbindicatormessage(self):
        module = "jpx/tseequities/indexstatistics/tseequities_indexstatistics_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/JapaneseYenCbIndicatorMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_marketvaluemessage(self):
        module = "jpx/tseequities/indexstatistics/tseequities_indexstatistics_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/MarketValueMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_numberofgainersdeclinersmessage(self):
        module = "jpx/tseequities/indexstatistics/tseequities_indexstatistics_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/NumberOfGainersDeclinersMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_rankingbynetchangeratemessage(self):
        module = "jpx/tseequities/indexstatistics/tseequities_indexstatistics_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/RankingByNetChangeRateMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_rankingbytradingvolumemessage(self):
        module = "jpx/tseequities/indexstatistics/tseequities_indexstatistics_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/RankingByTradingVolumeMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_rankingbyturnovermessage(self):
        module = "jpx/tseequities/indexstatistics/tseequities_indexstatistics_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/RankingByTurnoverMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_simplestockpriceaveragebyindustrymessage(self):
        module = "jpx/tseequities/indexstatistics/tseequities_indexstatistics_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/SimpleStockPriceAverageByIndustryMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_simplestockpriceaveragemessage(self):
        module = "jpx/tseequities/indexstatistics/tseequities_indexstatistics_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/SimpleStockPriceAverageMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_simpleyieldmessage(self):
        module = "jpx/tseequities/indexstatistics/tseequities_indexstatistics_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/SimpleYieldMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_vwapbymarketmessage(self):
        module = "jpx/tseequities/indexstatistics/tseequities_indexstatistics_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/VwapByMarketMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_weightedstockpriceaveragemessage(self):
        module = "jpx/tseequities/indexstatistics/tseequities_indexstatistics_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/WeightedStockPriceAverageMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_weightedyieldmessage(self):
        module = "jpx/tseequities/indexstatistics/tseequities_indexstatistics_v19_5.spicy"
        for payload in payloads.of("omi-data-packets/Jpx/TseEquities.IndexStatistics.Flex.v19.5/WeightedYieldMessage.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())


if __name__ == "__main__":
    unittest.main()
