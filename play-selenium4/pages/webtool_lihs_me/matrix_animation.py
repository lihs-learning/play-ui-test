from se_helper import SeQuery


class MatrixAnimationElem:
    @property
    def preset_selector(self):
        return '//*[@class="controllers"]//select[@name="preset"]'

    @property
    def plat_btn(self):
        return '//*[@class="controllers"]//button[text()="Play"]'

    @property
    def reset_btn(self):
        return '//*[@class="controllers"]//button[text()="Reset SVG"]'


class MatrixAnimationPage(MatrixAnimationElem):
    sq: SeQuery

    def __init__(self, sq: SeQuery):
        self.sq = sq

    def play_preset(self, name: str):
        self.sq.select_option_by_value(self.preset_selector, name)
        self.sq.click(self.plat_btn)

    def reset(self):
        self.sq.click(self.reset_btn)
