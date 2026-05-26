import argparse
from dataclasses import dataclass
from pathlib import Path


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


def parse_cli() -> XThesis2DocxCli:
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

