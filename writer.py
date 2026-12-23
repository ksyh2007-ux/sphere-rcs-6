import xml.etree.ElementTree as ET


class Writer:
    def save(self, f, wavelength, rcs):
        root = ET.Element("data")

        for i in range(len(f)):
            row = ET.SubElement(root, "row")
            ET.SubElement(row, "freq").text = str(int(f[i]))
            ET.SubElement(row, "lambda").text = str(wavelength[i])
            ET.SubElement(row, "rcs").text = str(rcs[i])

        ET.indent(root, space="    ")
        with open("result.xml", "w", encoding="utf-8") as file:
            file.write('<?xml version="1.1" encoding="UTF-8" ?>\n')
            file.write(ET.tostring(root, encoding="unicode"))
