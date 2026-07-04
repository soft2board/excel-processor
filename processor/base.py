import logging
from pathlib import Path
from typing import List, Optional

import pandas as pd

logger = logging.getLogger(__name__)


class BaseProcessor:
    def __init__(self, config: dict):
        self.config = config

    def load_file(self, filepath: str, sheet_name: Optional[str] = None) -> pd.DataFrame:
        path = Path(filepath)
        logger.info("Loading: %s", path)

        if path.suffix.lower() in (".xlsx", ".xls"):
            df = pd.read_excel(path, sheet_name=sheet_name or 0, dtype_backend="numpy_nullable")
        elif path.suffix.lower() == ".csv":
            encoding = self.config.get("encoding", "utf-8")
            try:
                df = pd.read_csv(path, encoding=encoding)
            except UnicodeDecodeError:
                df = pd.read_csv(path, encoding="latin-1")
        else:
            df = pd.read_csv(path)

        logger.info("Loaded: %d rows x %d cols", len(df), len(df.columns))
        return df

    def load_files(self, filepaths: List[str], sheet_name: Optional[str] = None) -> List[pd.DataFrame]:
        return [self.load_file(fp, sheet_name) for fp in filepaths]

    def save_file(self, df: pd.DataFrame, filename: str) -> str:
        output_dir = Path(self.config.get("output_dir", "output"))
        output_dir.mkdir(parents=True, exist_ok=True)
        filepath = output_dir / filename
        ext = Path(filename).suffix.lower()

        if ext == ".csv":
            df.to_csv(filepath, index=False, encoding=self.config.get("encoding", "utf-8-sig"))
        elif ext == ".xlsx":
            with pd.ExcelWriter(filepath, engine="openpyxl") as writer:
                df.to_excel(writer, index=False, sheet_name="Data")
        else:
            df.to_csv(filepath, index=False)

        logger.info("Saved: %s (%d rows)", filepath, len(df))
        return str(filepath)
