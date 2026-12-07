import time
import pytest
from _pytest.runner import runtestprotocol
from fixtures.browser import *
from fixtures.login import *
from utils.config import TEST_MAX_RERUNS, TEST_RERUN_DELAY


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_protocol(item, nextitem):
    """Auto-rerun test hingga TEST_MAX_RERUNS kali jika gagal (mis. karena heavy load)."""
    item.ihook.pytest_runtest_logstart(nodeid=item.nodeid, location=item.location)
    reports = []
    for attempt in range(TEST_MAX_RERUNS + 1):
        reports = runtestprotocol(item, nextitem=nextitem, log=False)
        if not any(rep.failed for rep in reports):
            break
        if attempt < TEST_MAX_RERUNS:
            time.sleep(TEST_RERUN_DELAY)

    for rep in reports:
        item.ihook.pytest_runtest_logreport(report=rep)
    item.ihook.pytest_runtest_logfinish(nodeid=item.nodeid, location=item.location)
    return True
