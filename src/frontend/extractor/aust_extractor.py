from typing import cast
from pylatexenc.latexwalker import LatexNode, LatexMacroNode
from .common import Extractor

class AustExtractor(Extractor):
    
    def __init__(self) -> None:
        pass

    def extract_include_command(self, node: LatexNode) -> str | None:
        if not isinstance(node, LatexMacroNode):
            return None

        macro_name = cast(str, node.macroname)
        match macro_name:
            case 'include' | 'input':
                # TODO: handle include command
                return None
            case _:
                return None
