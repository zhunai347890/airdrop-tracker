"""Airdrop research journal (safe skeleton)."""
from __future__ import annotations

import argparse
import csv
import json
from dataclasses import dataclass, asdict
from pathlib import Path


@dataclass
class AirdropRecord:
    project: str
    chain: str
    snapshot: str
    criteria: str = ""
    status: str = "watching"


class AirdropTracker:
    def __init__(self, data_file: str = "data/airdrops.json"):
        self.path = Path(data_file)
        self.records: list[AirdropRecord] = []
        self.load()

    def load(self) -> None:
        if self.path.exists():
            self.records = [AirdropRecord(**x) for x in json.loads(self.path.read_text(encoding="utf-8"))]

    def add(self, record: AirdropRecord) -> None:
        self.records.append(record)
        self.save()

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps([asdict(r) for r in self.records], indent=2, ensure_ascii=False), encoding="utf-8")

    def export_csv(self, out: str = "reports/airdrops.csv") -> str:
        p = Path(out)
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["project", "chain", "snapshot", "criteria", "status"])
            writer.writeheader()
            writer.writerows(asdict(r) for r in self.records)
        return str(p)

    def summary(self) -> dict:
        result: dict[str, int] = {}
        for r in self.records:
            result[r.status] = result.get(r.status, 0) + 1
        return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Airdrop research tracker")
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()
    tracker = AirdropTracker()
    if args.demo:
        tracker.add(AirdropRecord("example", "11155111", "2026-01-01", "public testnet activity", "watching"))
    print(json.dumps({"summary": tracker.summary(), "count": len(tracker.records)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
