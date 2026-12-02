"""Sample file: relative imports at various levels."""

# Level 1: from . import ...
# Level 4: from .... import ...

# Level 3: from ... import ...
from ...core import base_function

# Level 2: from .. import ...
from ..config import settings
from ..utils import *

# Relative import with star
from . import *

# Mixed: relative import of specific names with aliases
from . import (
    utils,
)

# Relative imports with module attribute access


# In a function
def use_relative_imports():
    from ..parent import parent_function
    from .local import local_function
    return local_function() + parent_function()


class RelativeImportUser:
    """Class that uses relative imports in methods."""

    def method_one(self):
        return utils.helper_function()

    def method_two(self):
        return settings.DEBUG

    async def async_method(self):
        return await base_function()


# Import at class level (valid in Python 3.7+)
