import logging
from pathlib import Path
from typing import List, Optional

import pandas as pd

from processor.base import BaseProcessor

logger = logging.getLogger(__name__)


class DataMerger(BaseProcessor):
    def merge(
        self,
        filepaths: List[str],
        join: Optional[str] = None,
        on: Optional[str] = None,
    ) -> pd.DataFrame:
        dataframes = self.load_files(filepaths)
        join = join or self.config.get("merge", {}).get("join", "outer")
        on = on or self.config.get("merge", {}).get("on")

        if len(dataframes) < 2:
            logger.warning("Need at least 2 files to merge")
            return dataframes[0] if dataframes else pd.DataFrame()

        if on:
            logger.info("Merging %d files on column '%s' (%s join)", len(dataframes), on, join)
            result = dataframes[0]
            for df in dataframes[1:]:
                result = pd.merge(result, df, on=on, how=join)
        else:
            logger.info("Concatenating %d files (%s join)", len(dataframes), join)
            result = pd.concat(dataframes, axis=0, join=join, ignore_index=True)

        logger.info("Merge complete: %d rows x %d cols", *result.shape)
        return result

    def merge_and_save(
        self,
        filepaths: List[str],
        output_path: str,
    ) -> str:
        df = self.merge(filepaths)
        return self.save_file(df, output_path)
