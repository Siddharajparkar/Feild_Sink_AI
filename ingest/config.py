"""Pipeline configuration: chunk size, overlap and batch size are config values, not constants."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    chunk_size_tokens: int = 400
    chunk_overlap: float = 0.15
    embed_batch_size: int = 16
