import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from api.fetch import get_ip

def test_get_ip_returns_string():
    result = get_ip()
    assert isinstance(result, str)
