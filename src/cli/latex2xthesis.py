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


def parse_cli() -> LaTeX2XThesisCli:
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

