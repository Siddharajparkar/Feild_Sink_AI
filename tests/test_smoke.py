from ingest.config import Config


def test_default_config():
    cfg = Config()
    assert cfg.chunk_size_tokens == 400
    assert cfg.chunk_overlap == 0.15
