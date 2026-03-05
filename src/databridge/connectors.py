"""
databridge.connectors
---------------------
Source and destination connector abstractions.
Extend these base classes to add new data sources.
"""

import os
from typing import List, Dict, Any


class SourceConnector:
    def __init__(self, config: dict):
        self.config = config
        self.source_type = config.get("type", "csv")

    def fetch_delta(self) -> List[Dict[str, Any]]:
        """Fetch records that have changed since last sync checkpoint."""
        if self.source_type == "csv":
            return self._fetch_csv()
        elif self.source_type == "postgres":
            return self._fetch_postgres()
        else:
            raise ValueError(f"Unknown source type: {self.source_type}")

    def _fetch_csv(self):
        import pandas as pd
        path = self.config.get("path", "./data/input.csv")
        df = pd.read_csv(path)
        return df.to_dict(orient="records")

    def _fetch_postgres(self):
        # Placeholder for postgres implementation
        raise NotImplementedError("Postgres source not yet implemented")


class DestConnector:
    def __init__(self, config: dict):
        self.config = config
        self.dest_type = config.get("type", "postgres")

    def write(self, records: List[Dict[str, Any]]) -> dict:
        """Write a batch of records to the destination."""
        if self.dest_type == "postgres":
            return self._write_postgres(records)
        else:
            raise ValueError(f"Unknown destination type: {self.dest_type}")

    def _write_postgres(self, records):
        # Placeholder for postgres write implementation
        return {"inserted": len(records), "updated": 0}
