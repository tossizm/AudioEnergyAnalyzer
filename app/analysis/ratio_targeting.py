import numpy as np
from app.analysis.spectrum import BANDS


def validate_ratio_target(target_pct):
    vals = np.asarray(target_pct, dtype=float)
    if vals.shape != (len(BANDS),):
        raise ValueError("目標比率は現在の10バンド分必要です。")
    if not np.all(np.isfinite(vals)):
        raise ValueError("目標比率には有限の数値を入力してください。")
    # BAND10 (16000–20000 Hz) may be 0.00%; BAND1–BAND9 must remain > 0.
    if np.any(vals[:len(BANDS)-1] <= 0.0) or vals[-1] < 0.0:
        raise ValueError("BAND1～BAND9は0.00%より大きく、BAND10は0.00%以上にしてください。")
    total = float(np.sum(vals))
    if not np.isclose(total, 100.0, atol=1e-6):
        raise ValueError(f"目標比率の合計は100.00%にしてください（現在 {total:.2f}%）。")
    return vals


def default_ratio_from_target_db(target_db):
    db = np.asarray(target_db, dtype=float)
    if db.shape != (len(BANDS),):
        raise ValueError("target_db は現在の10バンド分必要です。")
    power = np.power(10.0, db / 10.0)
    total = float(np.sum(power))
    if not np.isfinite(total) or total <= 0.0:
        return np.full(len(BANDS), 100.0 / len(BANDS), dtype=float)
    return power / total * 100.0


def target_db_from_ratio(target_pct, reference_target_db):
    """Convert normalized energy percentages back to target dB.

    Percentages determine relative levels, not a unique absolute dB offset.
    Preserve the selected reference's mean target_db while replacing its
    relative band balance, so the round-trip percentage ratio remains exact.
    """
    pct = validate_ratio_target(target_pct)
    reference = np.asarray(reference_target_db, dtype=float)
    if reference.shape != (len(BANDS),) or not np.all(np.isfinite(reference)):
        raise ValueError("参照 target_db は10個の有限値が必要です。")
    raw_db = 10.0 * np.log10(np.maximum(pct, 1e-12) / 100.0)
    return raw_db + (float(np.mean(reference)) - float(np.mean(raw_db)))




def serialize_reference_json(data):
    """Serialize a reference JSON document and verify it can be parsed back."""
    import json

    if not isinstance(data, dict):
        raise ValueError("リファレンスデータはJSONオブジェクトである必要があります。")
    target_db = data.get("target_db")
    if not isinstance(target_db, list) or len(target_db) != len(BANDS):
        raise ValueError("target_db は10個の値が必要です。")
    for key in ("tolerance_db", "priority_weight"):
        values = data.get(key)
        if not isinstance(values, list) or len(values) != len(BANDS):
            raise ValueError(f"{key} は10個の値が必要です。")
    serialized = json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\\n"
    json.loads(serialized)
    return serialized
