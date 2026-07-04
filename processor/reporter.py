import json
import logging
from pathlib import Path
from typing import Any, Dict, List, Optional

import pandas as pd

from processor.base import BaseProcessor

logger = logging.getLogger(__name__)


class DataReporter(BaseProcessor):
    def generate_summary(self, df: pd.DataFrame) -> Dict[str, Any]:
        report = {
            "rows": len(df),
            "columns": len(df.columns),
            "column_details": [],
        }

        for col in df.columns:
            col_info = {
                "name": col,
                "dtype": str(df[col].dtype),
                "non_null": int(df[col].notna().sum()),
                "null_count": int(df[col].isna().sum()),
                "null_pct": round(float(df[col].isna().mean() * 100), 2),
                "unique": int(df[col].nunique()),
            }

            if pd.api.types.is_numeric_dtype(df[col]):
                col_info.update({
                    "min": float(df[col].min()) if df[col].notna().any() else None,
                    "max": float(df[col].max()) if df[col].notna().any() else None,
                    "mean": round(float(df[col].mean()), 2) if df[col].notna().any() else None,
                })

            report["column_details"].append(col_info)

        return report

    def generate_report(self, df: pd.DataFrame, title: str = "Data Report") -> str:
        summary = self.generate_summary(df)

        lines = [
            f"# {title}",
            "",
            f"- **Rows:** {summary['rows']}",
            f"- **Columns:** {summary['columns']}",
            "",
            "## Column Details",
            "",
            "| Column | Type | Non-Null | Null % | Unique | Min | Max | Mean |",
            "|--------|------|----------|--------|--------|-----|-----|------|",
        ]

        for col in summary["column_details"]:
            lines.append(
                f"| {col['name']} "
                f"| {col['dtype']} "
                f"| {col['non_null']} "
                f"| {col['null_pct']}% "
                f"| {col['unique']} "
                f"| {col.get('min', '-')} "
                f"| {col.get('max', '-')} "
                f"| {col.get('mean', '-')} |"
            )

        content = "\n".join(lines)
        output_dir = Path(self.config.get("output_dir", "output"))
        output_dir.mkdir(parents=True, exist_ok=True)
        filepath = output_dir / "report.md"

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

        logger.info("Report saved: %s", filepath)
        return str(filepath)
