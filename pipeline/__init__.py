# pipeline package — exposes all four stages
from .ingest    import ingest_data
from .clean     import clean_data
from .transform import transform_data
from .analyze   import analyze_data

__all__ = ["ingest_data", "clean_data", "transform_data", "analyze_data"]
