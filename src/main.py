from pathlib import Path
from utils.tools import read_pattern, read_weights
import random


def calc_score(
    values: list[int],
    theta: list[float],
    weights: list[float],
    bias: float,
    step: float,
):
    length: int = len(values)
    a: float = 0
    for i in range(length):
        a += values[i] * weights[i] + bias

    predicted_y: bool = True if a >= 0 else False

    return a, predicted_y


def main():
    values, target = read_pattern(Path("./patterns/zero.txt"))
    weights42 = read_weights(Path("./weights/seed42.bin"))
    bias: float = -0.5
    step: float = 0.01
    theta: list[float] = [-0.1, 0.1]

    result = calc_score(values, theta, weights42, bias, step)
    print(result, target)


if __name__ == "__main__":
    main()
