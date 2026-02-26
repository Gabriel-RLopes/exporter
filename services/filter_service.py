import fnmatch


class FilterService:
    def __init__(
            self,
            filename_filters: list[str],
            copy_only_extensions: list[str]
    ) -> None:
        
        self.filename_filters = filename_filters
        self.copy_only_extensions = copy_only_extensions

    def should_process_file(self, file_name: str) -> bool:
        if not self.filename_filters:
            return True
        
        return any(
            fnmatch.fnmatch(file_name, pattern)
            for pattern in self.filename_filters
        )
    
    def should_copy_without_transformation(self, file_name:str) ->bool:
        return any(
            file_name.lower().endswith(extension.lower())
            for extension in self.copy_only_extensions
        )