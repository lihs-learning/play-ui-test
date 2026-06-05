import os
import shutil

import pytest

from se_helper import get_env
from se_helper.report_utils import add_img_to_report


@pytest.fixture(scope="session")
def env_opt():
    opt = {
        "auto_cleanup": os.getenv("AUTO_CLEANUP", "true") == "true",
    }
    return opt


@pytest.fixture(scope="session")
def cache_path(env_opt):
    cache_path_env = get_env()["cache-path"]
    # time_mark = datetime.now().strftime("%Y%m%d-%H%M%S")
    result = {
        # "logs": f"{cache_path_env['logs']}/{time_mark}"
        "logs": f"{cache_path_env['logs']}"
    }
    for path in result.values():
        os.makedirs(path, exist_ok=True)
    yield result
    if env_opt["auto_cleanup"]:
        for path in result.values():
            shutil.rmtree(path)


@pytest.fixture(scope="class")
def sq(request):
    from se_helper import SeQuery

    if request.cls:
        request.cls.sq = SeQuery("base_method")
        request.cls.sq.setUp()
        yield request.cls.sq
        request.cls.sq.tearDown()
    else:
        sq = SeQuery("base_method")
        sq.setUp()
        yield sq
        sq.tearDown()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item):
    # execute all other hooks to obtain the report object
    out = yield

    report = out.get_result()
    report.description = str(item.function.__doc__)

    # set a report attribute for each phase of a call, which can
    # be "setup", "call", "teardown"
    setattr(item, "report", report)


@pytest.fixture(scope="function", autouse=True)
def test_failed_check(request, sq):
    yield
    report = request.node.report
    if report.when == "call" and report.failed:
        add_img_to_report(sq.driver, "失败截图")


@pytest.fixture
def use_test_account(env_opt, sq):
    auth_info = sq.get_local_storage_item("auth-info")
    if auth_info != env_opt["auth_info"]:
        sq.set_local_storage_item("auth-info", env_opt["auth_info"])
        sq.refresh_page()
