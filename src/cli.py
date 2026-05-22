import argparse
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class LaTeX2XThesisCli:
    """CLI arguments for LaTeX2XThesis"""

    input_file: Path
    """The path to input LaTeX file"""
    output_file: Path
    """The path to output XThesis file"""
    config_file: Path
    """The path to LaTeX2XThesis configuration file"""
    resource_dir: Path
    """The path to resource directory for finding images and other resources referred in LaTeX file"""


def parse_latex2xthesis_cli() -> LaTeX2XThesisCli:
    """Parse CLI arguments for LaTeX2XThesis"""

    parser = argparse.ArgumentParser(
        prog="LaTeX to XThesis Converter",
        description="Convert your LaTeX thesis into XThesis intermediate format.",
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
        help="The path to output XThesis file",
        metavar="OUTPUT.xml",
    )
    parser.add_argument(
        "-c",
        "--config",
        dest="config_file",
        action="store",
        type=Path,
        required=True,
        help="The path to LaTeX2XThesis configuration file",
        metavar="CONFIG.toml",
    )
    parser.add_argument(
        "-r",
        "--resource-dir",
        dest="resource_dir",
        action="store",
        type=Path,
        required=True,
        help="The path to resource directory for finding images and other resources referred in LaTeX file",
        metavar="RESOURCE_DIR",
    )

    args = parser.parse_args()
    return LaTeX2XThesisCli(
        args.input_file, args.output_file, args.config_file, args.resource_dir
    )


@dataclass(frozen=True)
class XThesis2DocxCli:
    """CLI arguments for XThesis2Docx"""

    input_file: Path
    """The path to input XThesis file"""
    output_file: Path
    """The path to output Docx file"""
    config_file: Path
    """The path to XThesis2Docx configuration file"""
    resource_dir: Path
    """The path to resource directory for finding images and other resources referred in XThesis file"""


def parse_xthesis2docx_cli() -> XThesis2DocxCli:
    """Parse CLI arguments for XThesis2Docx"""

    parser = argparse.ArgumentParser(
        prog="XThesis to DOCX Converter",
        description="Convert your XThesis intermediate format into DOCX.",
    )
    parser.add_argument(
        "-i",
        "--input",
        dest="input_file",
        action="store",
        type=Path,
        required=True,
        help="The path to input XThesis file",
        metavar="INPUT.xml",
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
        "-c",
        "--config",
        dest="config_file",
        action="store",
        type=Path,
        required=True,
        help="The path to XThesis2Docx configuration file",
        metavar="CONFIG.toml",
    )
    parser.add_argument(
        "-r",
        "--resource-dir",
        dest="resource_dir",
        action="store",
        type=Path,
        required=True,
        help="The path to resource directory for finding images and other resources referred in XThesis file",
        metavar="RESOURCE_DIR",
    )

    args = parser.parse_args()
    return XThesis2DocxCli(
        args.input_file, args.output_file, args.config_file, args.resource_dir
    )


@dataclass(frozen=True)
class LaTeX2DocxCli:
    """CLI arguments for LaTeX2Docx"""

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


def parse_latex2docx_cli() -> LaTeX2DocxCli:
    """Parse CLI arguments for LaTeX2Docx"""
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
