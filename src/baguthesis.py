import tempfile
from pathlib import Path
import latex2xthesis
import xthesis2docx
from cli.baguthesis import LaTeX2DocxCli, parse_cli


def main(opts: LaTeX2DocxCli):
    with tempfile.TemporaryDirectory() as temp_dir:
        # Create a temporary directory and XThesis intermediate file in it
        temp_dir_path = Path(temp_dir).resolve()
        temp_xthesis_path = temp_dir_path / "temp.xthesis"
        # Break the options into frontend and backend options and run them respectively
        frontend_opts, backend_opts = opts.break_into(temp_xthesis_path)
        latex2xthesis.main(frontend_opts)
        xthesis2docx.main(backend_opts)


if __name__ == "__main__":
    main(parse_cli())
