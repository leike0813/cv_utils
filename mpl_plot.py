import os
from io import BytesIO
from pathlib import Path
import matplotlib as mpl
import numpy as np
import cv2


rc_config = {
    'figure.constrained_layout.use': True,
    'figure.dpi': 300,
    'axes.unicode_minus': True,
    'savefig.bbox': 'standard',
}
spec_context = {
    'legend.frameon': True,
    'legend.facecolor': 'white',
    'savefig.bbox': 'standard',
    'font.size': 10,
    'font.family': ['serif'],
    'font.serif': ['Times New Roman'],
    'font.sans-serif': ['Noto Serif CJK SC'],
    'axes.spines.top': False,
    'axes.spines.right': False,
    'xtick.top': False,
    'ytick.right': False,
    'axes.unicode_minus': True,
}

def save_figures(output, prefix, fld):
    if not Path(fld).exists():
        os.makedirs(fld)
    with mpl.rc_context(spec_context):
        if 'figure' in output.keys(): # single output
            with open(Path(fld) / '{}_{}.svg'.format(prefix, 'output'), 'w', encoding='utf-8') as f:
                output['figure'].savefig(f, format='svg')
        else: # multiple output
            for k, v in output.items():
                with open(Path(fld) / '{}_{}.svg'.format(prefix, k), 'w', encoding='utf-8') as f:
                    v['figure'].savefig(f, format='svg')

def save_images(output, prefix, fld):
    if not Path(fld).exists():
        os.makedirs(fld)
    if 'image' in output.keys():  # single output
        cv2.imwrite((Path(fld) / '{}_{}.png'.format(prefix, 'output')).as_posix(), output['image'])
    else:  # multiple output
        for k, v in output.items():
            cv2.imwrite((Path(fld) / '{}_{}.png'.format(prefix, k)).as_posix(), v['image'])

def fig2img(figure):
    buf = BytesIO()
    figure.savefig(buf, format='png')
    buf.seek(-0)
    img = cv2.imdecode(np.asarray(bytearray(buf.read())), cv2.IMREAD_COLOR)

    return {'figure': figure, 'image': img}