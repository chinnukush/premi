"""Coloured inline buttons.

Telegram supports three button colours: primary (blue), success (green) and
danger (red).  Native colours need a Pyrogram fork that knows the newer
MTProto layer (e.g. ``pyrogrammod``).  The pinned ``pyrofork`` does not, so this
helper falls back to a coloured dot in front of the label.  Nothing else in the
bot has to change when you switch library - ``Btn`` picks the right mode itself.

Usage:  Btn("Download", url=link, style="success")
If ``style`` is omitted a sensible colour is chosen from the button's purpose.
"""
from pyrogram.types import InlineKeyboardButton

try:  # available in pyrogrammod / other forks with styled-button support
    from pyrogram.types import KeyboardButtonStyle
except ImportError:  # pyrofork
    KeyboardButtonStyle = None

try:
    import inspect
    NATIVE = KeyboardButtonStyle is not None and "style" in inspect.signature(
        InlineKeyboardButton.__init__
    ).parameters
except Exception:
    NATIVE = False

PRIMARY, SUCCESS, DANGER = "primary", "success", "danger"

_FLAGS = {PRIMARY: "bg_primary", SUCCESS: "bg_success", DANGER: "bg_danger"}
_DOTS = {PRIMARY: "🔵", SUCCESS: "🟢", DANGER: "🔴"}


def _auto_style(callback_data, url):
    cb = callback_data.decode() if isinstance(callback_data, bytes) else callback_data
    if cb:
        if cb == "close":
            return DANGER
        if cb == "premium":
            return DANGER
        if cb.startswith("rfs_toggle_"):
            return SUCCESS
        return PRIMARY  # help / about / start / back / channel pickers
    if url and "share/url" in url:
        return SUCCESS
    return PRIMARY


def Btn(text, callback_data=None, url=None, style=None, **kwargs):
    """Drop-in replacement for InlineKeyboardButton that adds a colour."""
    style = style or _auto_style(callback_data, url)
    if callback_data is not None:
        kwargs["callback_data"] = callback_data
    if url is not None:
        kwargs["url"] = url

    if NATIVE:
        kwargs["style"] = KeyboardButtonStyle(**{_FLAGS[style]: True})
        return InlineKeyboardButton(text, **kwargs)

    return InlineKeyboardButton(f"{_DOTS[style]} {text}", **kwargs)
