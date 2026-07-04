import logging
from typing import Optional

import pandas as pd

from processor.base import BaseProcessor

logger = logging.getLogger(__name__)


class DataCleaner(BaseProcessor):
    def clean(self, df: pd.DataFrame) -> pd.DataFrame:
        cfg = self.config.get("clean", {})
        logger.info("Cleaning data...")

        if cfg.get("strip_whitespace", True):
            for col in df.select_dtypes(include="object"):
                df[col] = df[col].astype(str).str.strip()

        if cfg.get("remove_duplicates", True):
            before = len(df)
            df = df.drop_duplicates()
            removed = before - len(df)
            if removed:
                logger.info("Removed %d duplicate rows", removed)

        fill_value = cfg.get("fill_na", "")
        if fill_value is not None:
            df = df.fillna(fill_value)

        if cfg.get("drop_empty_rows", True):
            before = len(df)
            df = df.dropna(how="all")
            removed = before - len(df)
            if removed:
                logger.info("Removed %d empty rows", removed)

        if cfg.get("standardize_dates", True):
            for col in df.columns:
                if "date" in col.lower() or "time" in col.lower():
                    try:
                        df[col] = pd.to_datetime(df[col], errors="ignore")
                    except Exception:
                        pass

        logger.info("Cleaning done: %d rows", len(df))
        return df

    def clean_and_save(self, input_path: str, output_path: str) -> str:
        df = self.load_file(input_path)
        df = self.clean(df)
        return self.save_file(df, output_path)
