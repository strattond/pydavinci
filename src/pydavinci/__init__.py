from .wrappers import resolve as davinci  # noqa: F401

# Align to the DaVinci Resolve versioning scheme, which is <major>.<minor>.<patch>
# and include a fourth component which is our own patch level. This is useful for packaging and distribution purposes.
__version__ = "21.2.2.1"
