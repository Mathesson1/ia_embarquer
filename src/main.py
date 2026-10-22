from pathlib import Path
from utils.tools import read_pattern, DIGITS
import random
from time import time


def make_weights(theta: list[float], size: int) -> list[float]:
    if size <= 0 or len(theta) != 2:
        return []

    weights: list[float] = []

    gap = theta[1] - theta[0]
    min = theta[0]
    for _ in range(size):
        weights.append((random.random() * gap) + min)

    return weights


def calc_score(
    values: list[int],
    weights: list[float],
    bias: float,
):
    a: float = 0
    for i in range(len(values)):
        a += values[i] * weights[i] + bias

    predicted_y: int = 1 if a >= 0 else 0

    return a, predicted_y


def test(digit: str, theta: list[float], bias: float, step: float):
    values, target = read_pattern(Path(f"./patterns/{digit}.txt"))

    loops = 0

    ctheta = theta[:]
    cbias = bias

    length = len(values)
    weights = make_weights(ctheta, length)

    a, prediction = calc_score(values, weights, cbias)
    error = 0
    g = [0] * length
    gb = 0

    while prediction != target:
        error = target - prediction
        for i in range(length):
            g[i] = -error * values[i]
            weights[i] = weights[i] - step * g[i]
        gb = -error
        cbias = cbias - step * gb

        a, prediction = calc_score(values, weights, cbias)
        # print(f"Value: {a}\nPredicted: {prediction}\nTarget: {target}")
        loops += 1

    print(f"Correctly predicted {target} in {loops} loops")


def main():
    random.seed(time())

    bias: float = -0.5
    step: float = 0.01
    theta: list[float] = [-0.1, 0.1]

    test(DIGITS[0], theta, bias, step)
    test(DIGITS[1], theta, bias, step)


if __name__ == "__main__":
    main()
