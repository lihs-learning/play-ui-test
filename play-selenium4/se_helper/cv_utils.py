import typing

import aircv as ac
import cv2


def cv_find_template(
    source_path: str, target_path: str, diff_path: str | None = None
) -> typing.Union[float, None]:
    img_source = ac.imread(source_path)
    img_target = ac.imread(target_path)

    res = ac.find_template(img_source, img_target)

    if res is None:
        return None

    top_left, top_right, bottom_left, bottom_right = res["rectangle"]
    bgr_color = (0, 0, 255)
    stroke_width = 2

    if diff_path is not None:
        cv2.rectangle(img_source, top_left, bottom_right, bgr_color, stroke_width)
        _, img = cv2.imencode(".png", img_source)
        img.tofile(diff_path)

    return res["confidence"]
