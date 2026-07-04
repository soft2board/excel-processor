import logging
from typing import Dict, List, Optional

import pandas as pd

from processor.base import BaseProcessor

logger = logging.getLogger(__name__)


class DataTransformer(BaseProcessor):
    def transform(
        self,
        df: pd.DataFrame,
        rename: Optional[Dict[str, str]] = None,
        drop: Optional[List[str]] = None,
        date_format: Optional[str] = None,
        numeric_decimals: Optional[int] = None,
    ) -> pd.DataFrame:
        cfg = self.config.get("transform", {})
        df = df.copy()

        if rename:
            df = df.rename(columns=rename)
            logger.info("Renamed columns: %s", rename)

        if drop:
            df = df.drop(columns=[c for c in drop if c in df.columns], errors="ignore")
            logger.info("Dropped columns: %s", drop)

        date_fmt = date_format or cfg.get("date_format")
        if date_fmt:
            for col in df.select_dtypes(include="datetime64"):
                df[col] = df[col].dt.strftime(date_fmt)

        decimals = numeric_decimals or cfg.get("numeric_decimal")
        if decimals is not None:
            for col in df.select_dtypes(include="number"):
                df[col] = df[col].round(decimals)

        logger.info("Transform complete: %d rows x %d cols", *df.shape)
        return df

    def transform_and_save(
        self,
        input_path: str,
        output_path: str,
        **kwargs,
    ) -> str:
        df = self.load_file(input_path)
        df = self.transform(df, **kwargs)
        return self.save_file(df, output_path)
