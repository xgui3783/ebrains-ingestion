from typing import TypedDict

class WFTmpl(TypedDict):
    name: str
    desc: str
    param_names: list[str]
    required: list[str]

class JobStatus(TypedDict):
    id: str
    status: str
