"""
databridge.sync
---------------
Core sync engine. Handles incremental data movement between
configured source and destination connectors.
"""

import os
import time
import logging
from typing import Optional
from .connectors import SourceConnector, DestConnector
from .logger import get_logger

logger = get_logger(__name__)


class SyncEngine:
    """
    Orchestrates data sync between source and destination.
    Supports incremental sync with delta detection and retry logic.
    """

    def __init__(self, config: dict):
        self.config = config
        self.source = SourceConnector(config["source"])
        self.dest = DestConnector(config["destination"])
        self.batch_size = config.get("batch_size", 1000)
        self.retry_limit = config.get("retry_limit", 3)

    def run(self, dry_run: bool = False) -> dict:
        """
        Execute a full sync cycle.
        Returns a summary dict with counts and status.
        """
        logger.info("Starting sync cycle", dry_run=dry_run)
        summary = {"inserted": 0, "updated": 0, "skipped": 0, "errors": 0}

        try:
            records = self.source.fetch_delta()
            logger.info(f"Fetched {len(records)} records from source")

            for batch in self._batched(records, self.batch_size):
                if not dry_run:
                    result = self.dest.write(batch)
                    summary["inserted"] += result.get("inserted", 0)
                    summary["updated"] += result.get("updated", 0)
                else:
                    summary["skipped"] += len(batch)

        except Exception as e:
            logger.error("Sync cycle failed", error=str(e))
            summary["errors"] += 1

        logger.info("Sync cycle complete", **summary)
        return summary

    def _batched(self, records, size):
        for i in range(0, len(records), size):
            yield records[i : i + size]
