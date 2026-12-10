import numpy as np


def generate_anchors(feature_size: int, image_size: float, scales: list[float], aspect_ratios: list[float]) -> list[list[float]]:
    """
    Returns a list of [x1, y1, x2, y2] anchor boxes.
    """

    stride = image_size / feature_size

    output = []
    for i in range(feature_size):
        for j in range(feature_size):
            cx = (j + 0.5) * stride
            cy = (i + 0.5) * stride


            for s in scales:
                for r in aspect_ratios:
                    w = s * np.sqrt(r)
                    h = s / np.sqrt(r)

                    output.append([cx - w/2, cy - h/2, cx +w/2, cy + h/2])

    return output