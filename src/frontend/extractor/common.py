from abc import ABC, abstractmethod
from pylatexenc.latexwalker import LatexNode, LatexMacroNode

class Extractor(ABC):
    """
    An abstract base class for all extractors.

    Extractors are used to extract information from LaTeX nodes.
    """
    @abstractmethod
    def extract_include_command(self, node: LatexNode) -> str | None:
        """
        Extract the include command from a LaTeX node.
        
        :param node: The LaTeX node to extract the include command from.
        :return: The path to the include file, otherwise None.
        """
        pass



