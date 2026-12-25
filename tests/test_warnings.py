import subprocess
import sys
import unittest


class TestWarningFilters(unittest.TestCase):
    def test_import_keeps_future_warnings(self):
        # in a new interpreter, so that the filters of pytest don't matter
        code = (
            "import warnings\n"
            "warnings.resetwarnings()\n"
            "import sigmaepsilon.core\n"
            "with warnings.catch_warnings(record=True) as w:\n"
            "    warnings.warn('x', FutureWarning)\n"
            "assert len(w) == 1, w\n"
            "assert not any(f[0] == 'ignore' and f[2] is FutureWarning "
            "for f in warnings.filters), warnings.filters\n"
        )
        subprocess.run([sys.executable, "-c", code], check=True)


if __name__ == "__main__":
    unittest.main()
