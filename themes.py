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
        "border": "#E3D6EE",
        "input": "#FFFCFF",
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
        "border": "#EFD5DF",
        "input": "#FFFCFD",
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
        "border": "#D4E7DC",
        "input": "#FCFFFD",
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
        "border": "#E6D9C8",
        "input": "#FFFDFA",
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

def dialog_stylesheet(theme_name):
    """Return a complete, theme-aware stylesheet for the task settings dialog."""
    theme = THEMES.get(theme_name, THEMES["lavender"])
    bg = theme["background"]
    hero = theme["hero"]
    primary = theme["primary"]
    text = theme["text"]
    muted = theme["muted"]
    border = theme["border"]
    input_bg = theme["input"]
    button = theme["button"]
    hover = theme["hover"]
    primary_hover = theme["primary_hover"]

    return f"""
    QDialog {{
        background-color: {bg};
        color: {text};
        font-family: "Microsoft YaHei UI";
        font-size: 12px;
    }}
    QLabel {{ color: {text}; }}
    QLabel#sectionTitle {{
        color: {text};
        font-size: 17px;
        font-weight: 700;
        padding-top: 3px;
    }}
    QLabel#subtitle {{
        color: {muted};
        font-size: 11px;
    }}
    QLabel#taskStatus {{
        background-color: {hero};
        color: {text};
        border-radius: 9px;
        padding: 8px 10px;
        font-weight: 600;
    }}
    QCheckBox {{
        color: {text};
        spacing: 8px;
        padding: 3px 0;
    }}
    QCheckBox::indicator {{
        width: 17px;
        height: 17px;
        border: 1px solid {border};
        border-radius: 5px;
        background-color: {input_bg};
    }}
    QCheckBox::indicator:checked {{
        background-color: {primary};
        border: 1px solid {primary};
    }}
    QCheckBox::indicator:disabled {{
        background-color: {button};
        border-color: {border};
    }}
    QTimeEdit, QSpinBox, QComboBox {{
        background-color: {input_bg};
        color: {text};
        border: 1px solid {border};
        border-radius: 7px;
        padding: 6px 8px;
        min-height: 22px;
        selection-background-color: {primary};
    }}
    QTimeEdit:focus, QSpinBox:focus, QComboBox:focus {{
        border: 1px solid {primary};
    }}
    QComboBox QAbstractItemView {{
        background-color: {input_bg};
        color: {text};
        selection-background-color: {hero};
        border: 1px solid {border};
    }}
    QPushButton {{
        background-color: {button};
        color: {text};
        border: none;
        border-radius: 9px;
        padding: 9px 14px;
        min-height: 20px;
        font-weight: 600;
    }}
    QPushButton:hover {{ background-color: {hover}; }}
    QPushButton#primary {{
        background-color: {primary};
        color: white;
    }}
    QPushButton#primary:hover {{
        background-color: {primary_hover};
    }}
    QPushButton:disabled {{
        background-color: {button};
        color: {muted};
    }}
    QFrame[frameShape="4"] {{
        color: {border};
    }}
    """
