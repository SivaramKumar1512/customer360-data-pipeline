# tests/test_mask.py
from security.mask import mask_email

def test_mask():
    assert mask_email('jane.doe@example.com').startswith('jan***')
