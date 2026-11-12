from pathlib import Path
from utils.tools import read_pattern, DIGITS
import random
from time import time


def make_weights(theta: list[float], size: int) -> list[float]:
    """create a list of weights with the given range and size

    Args:
        theta (list[float]): range which will be used to create the weights
        size (int): the amount of weights to create

    Returns:
        list[float]: list of weights created with the given range and size
    """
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
) -> tuple[float, int]:
    """calculate the score and predict the digit

    Args:
        values (list[int]): a list of values describing the digit to be predicted
        weights (list[float]): a list of weights used to calculate the score
        bias (float): a bias value used to calculate the score

    Returns:
        tuple[float, int]: a tuple containing the calculated score and the predicted digit
    """
    a: float = 0
    for i in range(len(values)):
        a += values[i] * weights[i] + bias

    predicted_y: int = 1 if a >= 0 else 0

    return a, predicted_y


def train(digit: str, theta: list[float], bias: float, step: float):
    """a fonction to train the AI

    Args:
        digit (str): the name of the file to read the pattern from
        theta (list[float]): a range which will be used to create the weights
        bias (float): the bias value used to calculate the score
        step (float): the step use to correct the weights and bias when the prediction is wrong
    """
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

    # Training loop
    while prediction != target:
        error = target - prediction
        # Update weights and bias with the error and the step
        for i in range(length):
            g[i] = -error * values[i]
            weights[i] = weights[i] - step * g[i]
        gb = -error
        cbias = cbias - step * gb

        # calculate the new score with the updated weights and bias
        a, prediction = calc_score(values, weights, cbias)
        # print(f"Value: {a}\nPredicted: {prediction}\nTarget: {target}")
        loops += 1

    print(f"Correctly predicted {target} in {loops} loops")


def train_both(digit1: str, digit2: str, theta: list[float], bias: float, step: float):
    """the train function but with both file (1 and 0) and without updating the weights

    Args:
        digit1 (str): name of the file to read the first pattern from
        digit2 (str): name of the file to read the second pattern from
        theta (list[float]): range which will be used to create the weights
        bias (float): the bias value used to calculate the score
        step (float): the step use to correct the weights and bias when the prediction is wrong
    """
    values1, target1 = read_pattern(Path(f"./patterns/{digit1}.txt"))
    values2, target2 = read_pattern(Path(f"./patterns/{digit2}.txt"))

    loops = 0
    max_loops = 1000
    ctheta = theta[:]
    cbias = bias

    length = len(values1)
    weights = make_weights(ctheta, length)

    error = 0
    gb = 0

    order = random.randint(0, 1) == 0
    correct = False

    # training loop, stop after 1000 loops to avoid infinite loop
    while correct is False and loops <= max_loops:
        # predict one then the other
        _, prediction = (
                calc_score(values1, weights, cbias)
                if order
                else calc_score(values2, weights, cbias)
            )
        prediction_error = int(prediction == (target1 if order else target2))
        _, prediction = (
            calc_score(values2, weights, cbias)
            if order
            else calc_score(values1, weights, cbias)
        )
        # if the two prediction are correct prediction_error will be True, else it will be False
        prediction_error += int(prediction == (target1 if not order else target2))
        correct = prediction_error == 2

        # setup the next loop, if the prediction is wrong update the weights and bias
        error = prediction_error - prediction
        gb = -error
        cbias = cbias - step * gb
        loops += 1
        order = random.randint(0, 1) == 0

    if loops > max_loops:
        print("Failed")
    else:
        print(f"OK in {loops} loops")


def main():
    random.seed(time())

    bias: float = -0.5
    step: float = 0.01
    theta: list[float] = [-0.1, 0.1]

    # train(DIGITS[0], theta, bias, step)
    #train(DIGITS[1], theta, bias, step)

    train_both(DIGITS[0], DIGITS[1], theta, bias, step)


if __name__ == "__main__":
    main()
