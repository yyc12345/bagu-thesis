from pathlib import Path
from typing import Iterator
from pylatexenc import latexwalker
from cli.latex2xthesis import LaTeX2XThesisCli, parse_cli
from common import BaGuException
from logger import LOGGER


class LatexWalkerEnvironment:

    __loaded_texs: set[Path]
    """The set storing all loaded tex files to avoid circular including"""

    def __init__(self) -> None:
        self.__loaded_texs = set()

    def register_tex_filename(self, filename: Path) -> bool:
        """
        Register tex file name as loaded.

        :return: False if this file name is already registered, otherwise true.
        """
        if filename in self.__loaded_texs:
            return False
        else:
            self.__loaded_texs.add(filename)
            return True


class LatexWalker:
    
    environment: LatexWalkerEnvironment
    """The environment of this walker"""
    walker: latexwalker.LatexWalker | None
    """The underlying walker"""

    def __init__(self, environment: LatexWalkerEnvironment, filename: Path) -> None:
        # Check environment
        self.environment = environment
        
        # Try to load file.
        try:
            with open(filename, 'r') as f:
                self.walker = latexwalker.LatexWalker(f.read())
        except Exception as e:
            LOGGER.warning(f'Fail to read LaTeX file: {filename}. Reason: {e}.')
            self.walker = None

    def iter(self) -> Iterator[latexwalker.LatexNode]:
        if self.walker is not None:
            # get node list
            nodelists: list[latexwalker.LatexNode]
            (nodelists, _, _) = self.walker.get_latex_nodes()

            # special treat for command node for inserted document
            for node in nodelists:
                if isinstance(node, latexwalker.LatexMacroNode):
                    node.macroname
                    pass
                else:
                    yield node
                    






def main(opts: LaTeX2XThesisCli):
    pass


if __name__ == "__main__":
    main(parse_cli())
