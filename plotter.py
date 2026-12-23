import matplotlib.pyplot as plt


class Plotter:
    def draw(self, f, rcs):
        plt.figure(figsize=(9, 4.8))
        plt.plot(f / 1e6, rcs)
        plt.xlabel("Частота, МГц")
        plt.ylabel("ЭПР, м²")
        plt.grid()
        plt.tight_layout()
        plt.savefig("rcs.png", dpi=240)
        plt.show()
