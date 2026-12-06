"""Helpers for discovering Codal monthly-activity notices."""

from __future__ import annotations

from typing import Any

import pandas as pd

from .datasource import get_datasource
from .exceptions import CodalError
from .frames import cells_to_dataframe
from .models import Letter
from .search import CATEGORY_MONTHLY_ACTIVITY, LETTER_TYPE_MONTHLY_ACTIVITY, get_letter, search_letters
from .utils import get_ci, normalize_fa


def list_monthly_letters(
    symbol: str,
    *,
    from_date: str | None = None,
    to_date: str | None = None,
    max_reports: int | None = None,
    year_month: str | None = None,
    progress: Any = False,
    client: Any | None = None,
    use_cache: bool = True,
) -> list[Letter]:
    """Return monthly-activity notices for a symbol, newest first.

    ``year_month`` optionally matches a Jalali period written like ``1405/04``
    in the notice title. Returned values are the library's typed ``Letter``
    objects; use :func:`monthly_activity` to parse reports with a datasource.
    """
    if max_reports is not None and max_reports < 0:
        raise ValueError("max_reports باید نامنفی باشد")
    letters = list(search_letters(
        symbol,
        from_date=from_date,
        to_date=to_date,
        category=CATEGORY_MONTHLY_ACTIVITY,
        letter_type=LETTER_TYPE_MONTHLY_ACTIVITY,
        progress=progress,
        client=client,
        use_cache=use_cache,
        raise_if_empty=False,
    ))
    if year_month:
        period = normalize_fa(year_month).replace(" ", "")
        letters = [letter for letter in letters if period in normalize_fa(letter.title or "").replace(" ", "")]
    letters.sort(key=lambda letter: letter.tracing_no, reverse=True)
    if max_reports is not None:
        letters = letters[:max_reports]
    return letters


def find_monthly_letter(
    symbol: str,
    year_month: str,
    *,
    from_date: str | None = None,
    to_date: str | None = None,
    max_reports: int | None = None,
    client: Any | None = None,
    use_cache: bool = True,
) -> Letter:
    """Find the latest notice whose title contains a Jalali month (e.g. ``1405/04``)."""
    matches = list_monthly_letters(
        symbol,
        from_date=from_date,
        to_date=to_date,
        max_reports=max_reports,
        year_month=year_month,
        progress=False,
        client=client,
        use_cache=use_cache,
    )
    if not matches:
        raise CodalError(f"گزارش فعالیت ماهانه برای {symbol!r} در دورهٔ {year_month!r} پیدا نشد.")
    return max(matches, key=lambda letter: letter.tracing_no)


def latest_monthly_letter(
    symbol: str,
    *,
    from_date: str | None = None,
    to_date: str | None = None,
    client: Any | None = None,
    use_cache: bool = True,
) -> Letter:
    """Return the latest monthly-activity notice for a symbol."""
    letters = list_monthly_letters(
        symbol, from_date=from_date, to_date=to_date, max_reports=1,
        client=client, use_cache=use_cache,
    )
    if not letters:
        raise CodalError(f"گزارش فعالیت ماهانه برای {symbol!r} پیدا نشد.")
    return letters[0]


def _monthly_topic(title: str, sample: str = "") -> str:
    text = normalize_fa(f"{title} {sample}").replace("\u200c", " ").lower()
    rules = (
        ("production", ("مقدار تولید", "تولید", "production")),
        ("sales_qty", ("مقدار فروش", "فروش مقداری")),
        ("sales_amount", ("مبلغ فروش", "درآمد حاصل از فروش", "فروش ریالی")),
        ("materials", ("مواد اولیه", "مواد مصرفی", "خرید مواد", "مصرف مواد")),
        ("energy", ("انرژی", "برق", "گاز", "آب و سوخت", "سوخت")),
        ("currency", ("ارز", "منابع ارزی", "مصارف ارزی")),
        ("inventory", ("موجودی", "کالا")),
        ("sales", ("فروش", "sales")),
    )
    for topic, keywords in rules:
        if any(keyword in text for keyword in keywords):
            return topic
    return "other"


def get_monthly_activity(
    symbol: str,
    *,
    tracing_no: int | None = None,
    from_date: str | None = None,
    to_date: str | None = None,
    client: Any | None = None,
    use_cache: bool = True,
    store: Any | None = None,
) -> dict[str, Any]:
    """Read one monthly notice and group its datasource tables by topic.

    Set ``tracing_no`` to read a specific notice (including a correction).
    The result contains ``meta``, ``tables`` (topic to list of DataFrames), and
    ``all_frames`` (table title to DataFrame). Notices without a structured
    datasource are reported as ``CodalError``; use ``list_monthly_letters``
    to discover HTML/PDF-only notices too.
    """
    if tracing_no is None:
        letter = latest_monthly_letter(
            symbol, from_date=from_date, to_date=to_date,
            client=client, use_cache=use_cache,
        )
    else:
        letter = get_letter(tracing_no)
        if normalize_fa(letter.symbol or "") != normalize_fa(symbol):
            raise CodalError(
                f"اطلاعیه {tracing_no} متعلق به نماد {letter.symbol!r} است، نه {symbol!r}."
            )
        if not ("ماهانه" in normalize_fa(letter.title or "") or
                letter.raw.get("LetterType") in (58, "58")):
            raise CodalError(f"اطلاعیه {tracing_no} گزارش فعالیت ماهانه به نظر نمی‌رسد.")

    ds = get_datasource(letter, client=client, use_cache=use_cache, store=store)
    grouped: dict[str, list[pd.DataFrame]] = {}
    all_frames: dict[str, pd.DataFrame] = {}
    used: dict[str, int] = {}
    for sheet in get_ci(ds, "sheets") or []:
        sheet_title = str(get_ci(sheet, "title_Fa") or get_ci(sheet, "title") or get_ci(sheet, "aliasName") or "")
        for table in get_ci(sheet, "tables") or []:
            cells = get_ci(table, "cells") or []
            if not cells:
                continue
            df = cells_to_dataframe(cells)
            if df.empty:
                continue
            table_title = str(get_ci(table, "title") or get_ci(table, "title_Fa") or sheet_title or "جدول")
            sample = " ".join(str(value) for value in df.head(8).astype(object).to_numpy().ravel())
            topic = _monthly_topic(f"{sheet_title} {table_title}", sample)
            df.attrs["table_title"] = table_title
            df.attrs["topic"] = topic
            grouped.setdefault(topic, []).append(df)
            used[table_title] = used.get(table_title, 0) + 1
            key = table_title if used[table_title] == 1 else f"{table_title} ({used[table_title]})"
            all_frames[key] = df
    if not all_frames:
        raise CodalError(f"اطلاعیه {letter.tracing_no} دیتاسورس جدولی نداشت.")
    return {
        "meta": {
            "symbol": letter.symbol or symbol,
            "tracing_no": letter.tracing_no,
            "title": letter.title,
            "period_end": get_ci(ds, "periodEndToDate"),
            "unit_note": get_ci(ds, "unitNote"),
            "sent": letter.sent_date_time or letter.publish_date_time,
        },
        "tables": grouped,
        "all_frames": all_frames,
    }


def _monthly_first_frame(symbol: str, topic_order: tuple[str, ...], *, tracing_no: int | None = None, **kwargs: Any) -> pd.DataFrame:
    data = get_monthly_activity(symbol, tracing_no=tracing_no, **kwargs)
    for topic in topic_order:
        frames = data["tables"].get(topic) or []
        if frames:
            result = frames[0].copy()
            result.attrs.update(data["meta"])
            result.attrs["topic"] = topic
            return result
    if data["all_frames"]:
        result = next(iter(data["all_frames"].values())).copy()
        result.attrs.update(data["meta"])
        result.attrs["topic"] = "other"
        return result
    raise CodalError("جدول موردنظر در گزارش ماهانه پیدا نشد.")


def get_monthly_production_sales(symbol: str, *, tracing_no: int | None = None, **kwargs: Any) -> pd.DataFrame:
    """Return the first production/sales table in a monthly report."""
    return _monthly_first_frame(symbol, ("production", "sales_qty", "sales_amount", "sales"), tracing_no=tracing_no, **kwargs)


def get_monthly_materials(symbol: str, *, tracing_no: int | None = None, **kwargs: Any) -> pd.DataFrame:
    """Return the first raw-materials table; raise if no such table exists."""
    data = get_monthly_activity(symbol, tracing_no=tracing_no, **kwargs)
    frames = data["tables"].get("materials") or []
    if not frames:
        raise CodalError("جدول مواد اولیه/مصرفی در گزارش ماهانه پیدا نشد.")
    result = frames[0].copy()
    result.attrs.update(data["meta"])
    result.attrs["topic"] = "materials"
    return result
