"""مولّد تلقائياً — مكتبة tile_image_grid لـ APL.

مكتبة tile_image_grid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tile_image_grid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TILE_IMAGE_GRID_FUNCS = {
    "تيل_يماج_جريد_بروسيسور_يماج_بروسيسور": "tile_image_grid.processor.ImageProcessor",
    "تيل_يماج_جريد_بروسيسور_يماج_بروسيسور_ريكونستروكت_يماج": "tile_image_grid.processor.ImageProcessor.reconstruct_image",
    "تيل_يماج_جريد_بروسيسور_يماج_بروسيسور_قسّم_يماج": "tile_image_grid.processor.ImageProcessor.split_image",
    "تيل_يماج_جريد_كلي_مين": "tile_image_grid.cli.main",
    "تيل_يماج_جريد_يماج_سبليتير_قسّم_يماج": "tile_image_grid.image_splitter.split_image",
    "تيل_يماج_جريد_يماج_سبليتير_مين": "tile_image_grid.image_splitter.main",
    "تيل_يماج_جريد_يماج_سبليتير_يماج_سبليتير": "tile_image_grid.image_splitter.ImageSplitter",
    "تيل_يماج_جريد_يماج_سبليتير_يماج_سبليتير_بروسيس": "tile_image_grid.image_splitter.ImageSplitter.process",
    "تيل_يماج_جريد_يماج_سبليتير_يماج_سبليتير_جلب_سيل_ديمينسيونس": "tile_image_grid.image_splitter.ImageSplitter.get_cell_dimensions",
    "تيل_يماج_جريد_يماج_سبليتير_يماج_سبليتير_فاليدات_ينبوتس": "tile_image_grid.image_splitter.ImageSplitter.validate_inputs",
}

TILE_IMAGE_GRID_CONSTS = {
}

IMPORT_MODULES = ['tile_image_grid', 'tile_image_grid.cli', 'tile_image_grid.image_splitter', 'tile_image_grid.processor']
IMPORT_CHECK = r"(?<![\w.])(?:tile_image_grid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TILE_IMAGE_GRID_HELP = [
    "# tile_image_grid - مكتبة tile_image_grid للغة APL",
]

_TILE_IMAGE_GRID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tile_image_grid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TILE_IMAGE_GRID_CONSTS:
        return TILE_IMAGE_GRID_CONSTS[word]
    if word in TILE_IMAGE_GRID_FUNCS:
        return TILE_IMAGE_GRID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TILE_IMAGE_GRID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TILE_IMAGE_GRID_TOKEN.sub(_tile_image_grid_replace, text)
