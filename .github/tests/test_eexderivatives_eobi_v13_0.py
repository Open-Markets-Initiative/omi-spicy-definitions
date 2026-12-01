# Generated Spicy definition tests: spicy-driver parses captures from omi-data-packets

import os
import subprocess
import sys
import unittest

sys.path.insert(0, ".github/tests")

import payloads

SPICY_DRIVER = os.environ.get("SPICY_DRIVER", "spicy-driver")


class EexderivativesEobiV130Tests(unittest.TestCase):

    def test_executionsummary(self):
        module = "eex/eexderivatives/eobi/eexderivatives_eobi_v13_0.spicy"
        for payload in payloads.of("omi-data-packets/Eex/EexDerivatives.Eobi.Fbe.v13.0/ExecutionSummary.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_fullorderexecution(self):
        module = "eex/eexderivatives/eobi/eexderivatives_eobi_v13_0.spicy"
        for payload in payloads.of("omi-data-packets/Eex/EexDerivatives.Eobi.Fbe.v13.0/FullOrderExecution.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_heartbeat(self):
        module = "eex/eexderivatives/eobi/eexderivatives_eobi_v13_0.spicy"
        for payload in payloads.of("omi-data-packets/Eex/EexDerivatives.Eobi.Fbe.v13.0/Heartbeat.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_instrumentstatechange(self):
        module = "eex/eexderivatives/eobi/eexderivatives_eobi_v13_0.spicy"
        for payload in payloads.of("omi-data-packets/Eex/EexDerivatives.Eobi.Fbe.v13.0/InstrumentStateChange.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_instrumentsummary(self):
        module = "eex/eexderivatives/eobi/eexderivatives_eobi_v13_0.spicy"
        for payload in payloads.of("omi-data-packets/Eex/EexDerivatives.Eobi.Fbe.v13.0/InstrumentSummary.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_orderadd(self):
        module = "eex/eexderivatives/eobi/eexderivatives_eobi_v13_0.spicy"
        for payload in payloads.of("omi-data-packets/Eex/EexDerivatives.Eobi.Fbe.v13.0/OrderAdd.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_orderdelete(self):
        module = "eex/eexderivatives/eobi/eexderivatives_eobi_v13_0.spicy"
        for payload in payloads.of("omi-data-packets/Eex/EexDerivatives.Eobi.Fbe.v13.0/OrderDelete.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_ordermassdelete(self):
        module = "eex/eexderivatives/eobi/eexderivatives_eobi_v13_0.spicy"
        for payload in payloads.of("omi-data-packets/Eex/EexDerivatives.Eobi.Fbe.v13.0/OrderMassDelete.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_ordermodify(self):
        module = "eex/eexderivatives/eobi/eexderivatives_eobi_v13_0.spicy"
        for payload in payloads.of("omi-data-packets/Eex/EexDerivatives.Eobi.Fbe.v13.0/OrderModify.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_ordermodifysameprio(self):
        module = "eex/eexderivatives/eobi/eexderivatives_eobi_v13_0.spicy"
        for payload in payloads.of("omi-data-packets/Eex/EexDerivatives.Eobi.Fbe.v13.0/OrderModifySamePrio.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_partialorderexecution(self):
        module = "eex/eexderivatives/eobi/eexderivatives_eobi_v13_0.spicy"
        for payload in payloads.of("omi-data-packets/Eex/EexDerivatives.Eobi.Fbe.v13.0/PartialOrderExecution.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_productstatechange(self):
        module = "eex/eexderivatives/eobi/eexderivatives_eobi_v13_0.spicy"
        for payload in payloads.of("omi-data-packets/Eex/EexDerivatives.Eobi.Fbe.v13.0/ProductStateChange.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_productsummary(self):
        module = "eex/eexderivatives/eobi/eexderivatives_eobi_v13_0.spicy"
        for payload in payloads.of("omi-data-packets/Eex/EexDerivatives.Eobi.Fbe.v13.0/ProductSummary.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_snapshotorder(self):
        module = "eex/eexderivatives/eobi/eexderivatives_eobi_v13_0.spicy"
        for payload in payloads.of("omi-data-packets/Eex/EexDerivatives.Eobi.Fbe.v13.0/SnapshotOrder.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_testradereport(self):
        module = "eex/eexderivatives/eobi/eexderivatives_eobi_v13_0.spicy"
        for payload in payloads.of("omi-data-packets/Eex/EexDerivatives.Eobi.Fbe.v13.0/TesTradeReport.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_topofbook(self):
        module = "eex/eexderivatives/eobi/eexderivatives_eobi_v13_0.spicy"
        for payload in payloads.of("omi-data-packets/Eex/EexDerivatives.Eobi.Fbe.v13.0/TopOfBook.pcap"):
            result = subprocess.run([SPICY_DRIVER, module], input=payload, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode())


if __name__ == "__main__":
    unittest.main()
