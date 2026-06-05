from pathlib import Path

from seleniumbase import BaseCase

from .cv_utils import cv_find_template
from .report_utils import add_img_path_to_report
from .se_browser import get_driver


class SeQuery(BaseCase):
    def setUp(self, masterqa_mode=False):
        super(SeQuery, self).setUp()

    def tearDown(self):
        self.save_teardown_screenshot()  # On failure or "--screenshot"
        super(SeQuery, self).tearDown()

    def base_method(self):
        pass

    def get_new_driver(self, *args, **kwargs):
        """This method overrides get_new_driver() from BaseCase."""
        return get_driver()

    # MARK: - extend sb

    def find_img(
        self, target_img_path: str | Path, source_img_save_path: str | Path
    ) -> float:
        source_img_path = Path(source_img_save_path)
        self.driver.get_screenshot_as_file(str(source_img_path.absolute()))
        target_img_path = Path(target_img_path)
        diff_img_path = source_img_path.with_stem(source_img_path.stem + "-diff")
        confidence = cv_find_template(
            str(source_img_path.absolute()),
            str(target_img_path.absolute()),
            str(diff_img_path.absolute()),
        )
        add_img_path_to_report(str(source_img_path.absolute()), "屏幕截图")
        add_img_path_to_report(str(target_img_path.absolute()), "查找对象")
        add_img_path_to_report(str(diff_img_path.absolute()), "查找结果")
        return confidence or 0

    def value_of_css_property(
        self, selector, property_name: str, by="css selector", timeout=None
    ) -> str:
        elem = self.get_element(selector, by, timeout)
        if not elem:
            return ""
        return elem.value_of_css_property(property_name)
