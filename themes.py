import re

THEMES = {
    "lavender": {
        "name": "薰衣草紫",
        "background": "#FAF7FC",
        "hero": "#EFE3F8",
        "primary": "#A18CD1",
        "text": "#8964B0",
        "muted": "#AA96BB",
        "signed": "#E7D8F4",
        "card": "#FFFCFF",
        "cell": "#F3EEF7",
        "button": "#EDE2F5",
        "hover": "#E2D2F0",
        "primary_hover": "#9076C4",
    },
    "peach": {
        "name": "蜜桃奶油粉",
        "background": "#FFF5F7",
        "hero": "#F9E1E8",
        "primary": "#D99BAE",
        "text": "#B5758D",
        "muted": "#C49BAA",
        "signed": "#F1D1DD",
        "card": "#FFFCFD",
        "cell": "#F8EAF0",
        "button": "#F5DFE7",
        "hover": "#EFCFDA",
        "primary_hover": "#C8879E",
    },
    "mint": {
        "name": "清新薄荷绿",
        "background": "#F3FAF6",
        "hero": "#E0EFE6",
        "primary": "#87B4A0",
        "text": "#598D76",
        "muted": "#92B1A2",
        "signed": "#CFE6D9",
        "card": "#FCFFFD",
        "cell": "#EAF3EE",
        "button": "#DCECE3",
        "hover": "#CDE3D7",
        "primary_hover": "#73A38D",
    },
    "cream": {
        "name": "暖调奶油白",
        "background": "#FCF8F1",
        "hero": "#F0E5D5",
        "primary": "#BBA184",
        "text": "#967A5C",
        "muted": "#B8A38C",
        "signed": "#E9D9C3",
        "card": "#FFFDFA",
        "cell": "#F3EDE4",
        "button": "#EFE4D6",
        "hover": "#E6D6C2",
        "primary_hover": "#A98C6C",
    },
}


COLOR_MAP = {
    "#FAF7FC": "background",
    "#EFE3F8": "hero",
    "#A18CD1": "primary",
    "#8964B0": "text",
    "#AA96BB": "muted",
    "#E7D8F4": "signed",
    "#FFFCFF": "card",
    "#F3EEF7": "cell",
    "#EDE2F5": "button",
    "#E2D2F0": "hover",
    "#9076C4": "primary_hover",
    "#9171B8": "text",
    "#9270B8": "text",
    "#8967AD": "text",
    "#665674": "text",
    "#826C98": "text",
    "#F4EEF8": "cell",
    "#E9DFF1": "signed",
    "#A69BAD": "muted",
    "#E8E4EC": "button",
    "#B5ADBE": "muted",
}


def recolor(style, theme_name):
    theme = THEMES.get(
        theme_name, THEMES["lavender"]
    )

    def replace(match):
        color = match.group(0).upper()
        key = COLOR_MAP.get(color)

        return theme[key] if key else color

    return re.sub(
        r"#[0-9a-fA-F]{6}\b",
        replace,
        style,
    )