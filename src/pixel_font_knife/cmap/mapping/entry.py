from __future__ import annotations

from collections import UserDict
from typing import Any

from pixel_font_knife.cmap.mapping.reference import CmapGlyphReference
from pixel_font_knife.glyph.common import check_flavor


class CmapMappingEntry(UserDict[str | None, CmapGlyphReference]):
    """Map target flavors to concrete glyph references for one target code point.

    ``None`` denotes the default target flavor; ``'*'`` copies the source glyph's
    entire variant set. Wildcard structure is checked when ``CmapMapping`` loads
    or saves data and when ``CmapContext`` applies mappings.
    """

    def __setitem__(self, key: Any, item: Any) -> None:
        if key is not None and key != '*':
            check_flavor(key)

        if not isinstance(item, CmapGlyphReference):
            raise TypeError(f'illegal value type: {type(item).__name__!r}')

        super().__setitem__(key, item)
