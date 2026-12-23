import numpy as np
from reader import Reader
from sphere import Sphere
from writer import Writer
from plotter import Plotter

# 1. Читаем данные варианта 6
reader = Reader()
d, fmin, fmax = reader.read("task_rcs_01.xml", 6)

# 2. Считаем ЭПР для 891 частоты (шаг 1 МГц)
f = np.linspace(fmin, fmax, 891)
sphere = Sphere()
wavelength, rcs = sphere.calculate(d, f)

# 3. Сохраняем результат
writer = Writer()
writer.save(f, wavelength, rcs)

# 4. Строим график
plotter = Plotter()
plotter.draw(f, rcs)
