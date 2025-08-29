from importlib.metadata import PackageNotFoundError, version, files, PackagePath

try:
    __version__ = version(__package__)
except PackageNotFoundError:
    # package is not installed
    pass
