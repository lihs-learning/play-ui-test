import time

import allure


def add_img_to_report(driver, step_name: str, wait: int = 0):
    if wait > 0:
        time.sleep(wait)
    allure.attach(
        driver.get_screenshot_as_png(), step_name + ".png", allure.attachment_type.PNG
    )


def add_img_path_to_report(img_path: str, name: str):
    allure.attach.file(
        img_path,
        name,
        allure.attachment_type.PNG,
    )
