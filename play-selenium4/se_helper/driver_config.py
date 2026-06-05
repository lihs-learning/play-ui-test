import tomllib
from typing import Any

from selenium.webdriver import ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.core.driver_cache import DriverCacheManager


def get_env(conf_path: str = "./environment.toml"):
    with open(conf_path, "rb") as env_file:
        env = tomllib.load(env_file)

    # TODO: support variables in toml file

    return env


def get_driver_options(env) -> ChromeOptions:
    app_env = env["app"]

    if "chrome-driver" in env:
        chrome_opt = get_chrome_driver_options(env["chrome-driver"])
        if "binary-path" in app_env:
            chrome_opt.binary_location = app_env["binary-path"]
        if "debugger-address" in app_env:
            chrome_opt.debugger_address = app_env["debugger-address"]
        return chrome_opt
    else:
        raise ValueError("unknown driver config")


def get_chrome_driver_options(chrome_driver_env) -> ChromeOptions:
    chrome_opt = ChromeOptions()
    for opt_item in chrome_driver_env["options"]["argument"]:
        chrome_opt.add_argument(opt_item)
    for experimental_option in chrome_driver_env["options"]["experimental-option"]:
        chrome_opt.add_experimental_option(
            experimental_option["name"], experimental_option["value"]
        )
    return chrome_opt


def get_chrome_service(env) -> ChromeService:
    chrome_driver_env = env["chrome-driver"]
    if "path" in chrome_driver_env:
        driver_path = chrome_driver_env["path"]
    else:
        driver_manager_opt: dict[str, Any] = {
            "chrome_type": "chromium",
        }
        cache_kwargs = {}
        if "download-path" in chrome_driver_env:
            cache_kwargs["root_dir"] = chrome_driver_env["download-path"]
        if "cache-days" in chrome_driver_env:
            cache_kwargs["valid_range"] = chrome_driver_env["cache-days"]
        if cache_kwargs:
            driver_manager_opt["cache_manager"] = DriverCacheManager(**cache_kwargs)
        if "download-url" in chrome_driver_env:
            driver_manager_opt["url"] = chrome_driver_env["download-url"]
        if "latest-release-url" in chrome_driver_env:
            driver_manager_opt["latest_release_url"] = chrome_driver_env[
                "latest-release-url"
            ]
        if "version" in chrome_driver_env:
            driver_manager_opt["driver_version"] = chrome_driver_env["version"]

        driver_path = ChromeDriverManager(**driver_manager_opt).install()
    return ChromeService(executable_path=driver_path)
