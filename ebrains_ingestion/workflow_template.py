import sys
from textwrap import dedent

from .config import BASEURL
from .util import iter_paginate
from .const import WFTmpl


def _find(name: str = None):
    workflowspecs: list[WFTmpl] = list(iter_paginate(f"{BASEURL}/workflow_specs"))
    return [s for s in workflowspecs if name is None or s["name"] == name]


def ls():
    wfts = _find()
    for wft in wfts:
        msg = dedent(f"""{wft['name']}:
        {wft['desc']}

        """)
        print(msg, file=sys.stderr)


def show(name: str):
    single = _find(name=name)
    if len(single) == 0:
        raise FileNotFoundError
    if len(single) > 1:
        raise RuntimeError
    single, = single
    msg = dedent(f"""{single['name']}
    {single['desc']}

    param_names:
        {", ".join(single['param_names'])}

    required:
        {", ".join(single['required'])}
    """)
    print(msg, file=sys.stderr)
