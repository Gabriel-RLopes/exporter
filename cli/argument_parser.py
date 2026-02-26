import argparse
from dataclasses import dataclass


@dataclass
class CommandLineArguments:
    source_directories: str
    destinations_directories: str
    filename_filters: list[str]
    copy_only_extensions: list[str]
    force_reload: bool
    enable_md5_validation: bool


def parse_command_line_arguments() -> CommandLineArguments:
    argument_parser = argparse.ArgumentParser(
        description='sistema de exportacao de arquivos'
    )

    argument_parser.add_argument('-s', '--source', required=True)
    argument_parser.add_argument('-d', '--destination', required=True)
    argument_parser.add_argument('-f', '--filter', default='')
    argument_parser.add_argument('-c', '--copy-only', default='')
    argument_parser.add_argument('-r', '--reload', action='store_true')
    argument_parser.add_argument('--md5', action='store_true')

    parsed = argument_parser.parse_args()

    return CommandLineArguments(
        source_directories=parsed.source,
        destinations_directories=parsed.destination,
        filename_filters=[f.strip() for f in parsed.filter.split(';') if f.strip()],
        copy_only_extensions=[ext.strip() for ext in parsed.copy_only.split(';') if ext.split()],
        force_reload=parsed.reload,
        enable_md5_validation=parsed.md5
    )