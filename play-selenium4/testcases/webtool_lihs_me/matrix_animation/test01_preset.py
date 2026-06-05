import allure
import pytest

from pages.webtool_lihs_me.matrix_animation import MatrixAnimationPage


@pytest.fixture(scope="class")
def matrix_animation_page(sq):
    page = MatrixAnimationPage(sq)
    page.sq.get('https://webtool.lihs.me/matrix-animation')
    return page


@pytest.fixture(scope="class")
def clear_result(matrix_animation_page):
    matrix_animation_page.reset()
    yield


class TestPreset:
    @allure.title("播放预设动画")
    def test_preset(self, matrix_animation_page):
        matrix_animation_page.play_preset('s2')
        matrix_animation_page.sq.wait(5)
