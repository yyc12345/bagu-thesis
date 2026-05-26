import argparse
from dataclasses import dataclass
from pathlib import Path
from .latex2xthesis import LaTeX2XThesisCli
from .xthesis2docx import XThesis2DocxCli


@dataclass(frozen=True)
class LaTeX2DocxCli:
    """CLI arguments for LaTeX2Docx (BaGuThesis)"""

    input_file: Path
    """The path to input LaTeX file"""
    output_file: Path
    """The path to output Docx file"""
    frontend_config_file: Path
    """The path to LaTeX2XThesis configuration file"""
    backend_config_file: Path
    """The path to XThesis2Docx configuration file"""
    resource_dir: Path
    """The path to resource directory for finding images and other resources referred in file"""

    def break_into(
        self, intermediate_file: Path
    ) -> tuple[LaTeX2XThesisCli, XThesis2DocxCli]:
        """
        Break this config into LaTeX2XThesis and XThesis2Docx configs

        :param intermediate_file: The path to intermediate XThesis file
        :return: A tuple of broken LaTeX2XThesis and XThesis2Docx configs
        """
        return (
            LaTeX2XThesisCli(
                self.input_file,
                intermediate_file,
                self.frontend_config_file,
                self.resource_dir,
            ),
            XThesis2DocxCli(
                intermediate_file,
                self.output_file,
                self.backend_config_file,
                self.resource_dir,
            ),
        )


def parse_cli() -> LaTeX2DocxCli:
    """Parse CLI arguments for LaTeX2Docx (BaGuThesis)"""
    parser = argparse.ArgumentParser(
        prog="LaTeX to DOCX Converter",
        description="Convert your LaTeX thesis into DOCX.",
    )
    parser.add_argument(
        "-i",
        "--input",
        dest="input_file",
        action="store",
        type=Path,
        required=True,
        help="The path to input LaTeX file",
        metavar="INPUT.tex",
    )
    parser.add_argument(
        "-o",
        "--output",
        dest="output_file",
        action="store",
        type=Path,
        required=True,
        help="The path to output Docx file",
        metavar="OUTPUT.docx",
    )
    parser.add_argument(
        "-f",
        "--frontend-config",
        dest="frontend_config_file",
        action="store",
        type=Path,
        required=True,
        help="The path to LaTeX2XThesis configuration file",
        metavar="FRONTEND-CONFIG.toml",
    )
    parser.add_argument(
        "-b",
        "--backend-config",
        dest="backend_config_file",
        action="store",
        type=Path,
        required=True,
        help="The path to XThesis2Docx configuration file",
        metavar="BACKEND-CONFIG.toml",
    )
    parser.add_argument(
        "-r",
        "--resource-dir",
        dest="resource_dir",
        action="store",
        type=Path,
        required=True,
        help="The path to resource directory for finding images and other resources referred in file",
        metavar="RESOURCE_DIR",
    )

    args = parser.parse_args()
    return LaTeX2DocxCli(
        args.input_file,
        args.output_file,
        args.frontend_config_file,
        args.backend_config_file,
        args.resource_dir,
    )
