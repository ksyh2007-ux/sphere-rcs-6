import xml.etree.ElementTree as ET


class Reader:
    def read(self, filename, number):
        with open(filename, encoding="utf-8") as file:
            content = file.read().replace('version="1.1"', 'version="1.0"')

        root = ET.fromstring(content)

        for variant in root.findall("variant"):
            if int(variant.get("number")) == number:
                d = float(variant.get("D"))
                fmin = float(variant.get("fmin"))
                fmax = float(variant.get("fmax"))
                return d, fmin, fmax

        raise ValueError("Вариант не найден")
