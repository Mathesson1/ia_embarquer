import matplotlib.pyplot as plt


class Analytic:
    noise_list: dict[int, dict[float, list[float]]]
    """
    target a specific number, with the amount of error depending on the noise.
    ```
    {target_number: {noise_value: error_list[]}}
    ```
    """
    target_list: dict[int, list[float]] = {}
    """
    target a specific number, with the amount of error by steps.
    ```
    {target_number: error_list[]}
    ```
    """

    def __init__(self):
        pass

    def add_noise_error(
        self,
        target_number: int,
        noise: float,
        error: float,
    ):
        if target_number not in self.noise_list:
            self.noise_list[target_number] = {}
        if noise not in self.noise_list[target_number]:
            self.noise_list[target_number][noise] = []
        self.noise_list[target_number][noise].append(error)

    def add_raw_error(self, target_number: int, error: float):
        if target_number not in self.target_list:
            self.target_list[target_number] = []
        self.target_list[target_number].append(error)

    def plot(self):
        # plot errors by number
        for n in self.target_list.keys():
            x_axis = [i for i in range(len(self.target_list[n]))]
            plt.plot(x_axis, self.target_list[n], label=f"{n} errors")  # type: ignore

        plt.figure("plot_error")  # type: ignore

        # plot noise error
        for n in self.noise_list.keys():
            for noise in self.noise_list[n].keys():
                x_axis = [i for i in range(len(self.noise_list[n][noise]))]
                plt.plot(x_axis, self.,noise_list[n][noise], label=f"{n} errors for {noise} noise")  # type: ignore

        plt.figure("plog_noise") #type: ignore
        plt.show() #type: ignore