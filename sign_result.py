import json

from datetime import datetime, timezone, timedelta


BEIJING_TZ = timezone(timedelta(hours=8))

RESULT_PREFIX = "SIGN_RESULT:"


def emit_result(sign_data, action="query"):
    now = datetime.now(BEIJING_TZ)

    signed_days = sorted(
        set(int(day) for day in sign_data["list"])
    )

    result = {
        "success": True,
        "action": action,
        "date": now.strftime("%Y-%m-%d"),
        "year": now.year,
        "month": now.month,
        "today": now.day,
        "signed_today": now.day in signed_days,
        "continuous": int(sign_data["continuous"]),
        "total": int(sign_data["total"]),
        "this_month": int(sign_data["thisMonth"]),
        "signed_days": signed_days,
        "updated_at": now.isoformat(),
    }

    print(
        RESULT_PREFIX
        + json.dumps(result, ensure_ascii=False),
        flush=True,
    )

    return result


def emit_error(error):
    result = {
        "success": False,
        "error_type": type(error).__name__,
        "message": str(error),
    }

    print(
        RESULT_PREFIX
        + json.dumps(result, ensure_ascii=False),
        flush=True,
    )