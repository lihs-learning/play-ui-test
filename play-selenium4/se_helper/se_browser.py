from selenium.webdriver import Chrome as ChromeDriver
from selenium.webdriver import Remote as RemoteDriver
from selenium.webdriver.remote.webdriver import WebDriver

from .driver_config import get_chrome_service, get_driver_options, get_env


def get_driver(conf_path: str = "./environment.toml") -> WebDriver:
    env = get_env(conf_path)
    driver_options = get_driver_options(env)
    if "remote-driver" in env:
        remote_driver_env = env["remote-driver"]
        driver_options.set_capability(
            "browserVersion", remote_driver_env["browser-version"]
        )
        driver_options.set_capability(
            "platformName", remote_driver_env["platform-name"]
        )
        driver_options.set_capability("se:name", remote_driver_env["test-name"])
        return RemoteDriver(remote_driver_env["url"], options=driver_options)
    elif "chrome-driver" in env:
        return ChromeDriver(
            service=get_chrome_service(env),
            options=driver_options,
        )
    else:
        raise ValueError("unknown driver config")


def open_browser(
    init_url: str | None = None, conf_path: str = "./environment.toml"
) -> WebDriver:
    driver = get_driver(conf_path)

    if init_url is not None:
        driver.get(init_url)

    return driver
