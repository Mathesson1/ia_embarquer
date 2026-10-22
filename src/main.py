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


def train(digit: str, theta: list[float], bias: float, step: float):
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


def train_both(digit1: str, digit2: str, theta: list[float], bias: float, step: float):
    values1, target1 = read_pattern(Path(f"./patterns/{digit1}.txt"))
    values2, target2 = read_pattern(Path(f"./patterns/{digit2}.txt"))

    loops = 0

    ctheta = theta[:]
    cbias = bias

    length = len(values1)
    weights = make_weights(ctheta, length)

    error = 0
    g = [0] * length
    gb = 0

    order = random.randint(0, 1) == 0
    _, prediction = (
        calc_score(values1, weights, cbias)
        if order
        else calc_score(values2, weights, cbias)
    )
    correct = False

    while correct == False and loops <= 1000:
        prediction_error = prediction == (target1 if order else target2)
        _, prediction = (
            calc_score(values2, weights, cbias)
            if not order
            else calc_score(values1, weights, cbias)
        )
        prediction_error += prediction == (target1 if not order else target2)
        correct = prediction_error == 0

        error = prediction_error - prediction
        gb = -error
        cbias = cbias - step * gb
        loops += 1

    if loops > 1000:
        print("Failed")
    else:
        print(f"OK in {loops} loops")


def main():
    random.seed(time())

    bias: float = -0.5
    step: float = 0.01
    theta: list[float] = [-0.1, 0.1]

    train(DIGITS[0], theta, bias, step)
    train(DIGITS[1], theta, bias, step)

    train_both(DIGITS[0], DIGITS[1], theta, bias, step)


if __name__ == "__main__":
    main()
