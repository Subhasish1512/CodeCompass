"""Sample file: various import styles including aliases and relative imports."""

# Standard library imports
from collections import defaultdict
from typing import Dict, List

# Third-party imports (simulated)
from django.db import models

# Aliased imports
# From-imports with aliases
# Relative imports
# Import with star (not recommended but valid)
from mypackage.utils import *

# Conditional imports
try:
    import optional_dependency
    HAS_OPTIONAL = True
except ImportError:
    optional_dependency = None
    HAS_OPTIONAL = False

# Import inside function (local import)
def function_with_local_import():
    import math
    return math.pi


class MyModel(models.Model):
    """Django-like model showing inheritance."""
    name = models.CharField(max_length=100)
    value = models.IntegerField(default=0)

    class Meta:
        db_table = "my_model"


def process_data(data: List[Dict]) -> Dict:
    """Function using imported modules."""
    result = defaultdict(list)
    for item in data:
        result[item.get("key", "default")].append(item)
    return dict(result)


async def async_fetch(url: str) -> dict:
    """Async function using imported aiohttp (simulated)."""
    # Simulated: response = await aiohttp.get(url)
    return {"url": url, "status": 200}