#!/usr/bin/python3
import os
import sys
from PIL import Image

def ngl_name(string):
    """Makes string an almost directly usable C identifier.
    May start with a digit, so only use as suffix."""
    return "".join([c if c.isalnum() else "_" for c in string])

def color2ngl(r, g, b, _=0):
    # RGB111 for now
    return (r & 0b10000000) >> 7 | (g & 0b10000000) >> 6 | (b & 0b10000000) >> 5

def tex2ngl(src):
    """Converts src to C header containing nGL TEXTURE. Returns tuple(code, object name, tuple(w, h))."""
    img = Image.open(src).convert(mode="RGBA")
    width, height = img.size
    name = ngl_name(os.path.splitext(os.path.basename(src))[0])

    out = "static constexpr const COLOR texdata_{name}[] = {{\n".format(name=name)
    has_transparency = "false"
    i = 0
    for rgb in img.get_flattened_data():
        r, g, b, a = rgb
        color = color2ngl(r, g, b, a)

        # RGB111 does not use any but the low 3 bits ATM
        if a < 0x80:
            has_transparency = "true"
            color = 0x80

        out += "0x" + format(color, "02x") + ", "
        i += 1
        if i % width == 0:
            out += "\n    "
    out += "};\n\n"

    out += """static constexpr const TEXTURE {name} = {{
.width = {width},
.height = {height},
.has_transparency = {has_transparency},
.transparent_color = 0x80,
.bitmap = const_cast<COLOR*>(texdata_{name})
}};

""".format(name=name, width=width, height=height, has_transparency=has_transparency)

    return out, "tex_" + name, (width, height)

def main(argv):
    if len(argv) != 2 and len(argv) != 3:
        print("Usage: tex2ngl.py <input.png> (<output.h>)\nDoes not yet support transparency")
        return 2

    outputpath = argv[2] if len(argv) > 2 else os.path.splitext(argv[1])[0] + ".h"
    return 0 if open(outputpath, "w").write(tex2ngl(argv[1])[0]) else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv))
    
