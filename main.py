from pathlib import Path

from cli.argument_parser import parse_command_line_arguments
from core.exportmanager import ExportManager
from utils.logger_config import configure_logger


def main() -> None:
    configure_logger()
    parsed_arguments = parse_command_line_arguments()

    source_directories = [ 
        Path(directory.strip()).resolve()
        for directory in parsed_arguments.source_directories.split(';')
    ]
    
    destination_directories = [
        Path(directory.strip()).resolve()
        for directory in parsed_arguments.destination_directories.split(';')
    ]

    export_manager = ExportManager(
        source_directories=source_directories,
        destination_directories=destination_directories,
        filename_filters=parsed_arguments.filename_filters,
        copy_only_extensions=parsed_arguments.copy_only_extensions,
        force_reload=parsed_arguments.force_reload,
        enable_md5_validation=parsed_arguments.enable_md5_validation,
        max_worker_threads=8
    )

    export_manager.execute_export()


if __name__ == '__main__':
    main()