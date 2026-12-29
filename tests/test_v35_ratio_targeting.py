from pathlib import Path
import json
import numpy as np
import soundfile as sf

ROOT = Path(__file__).parents[1]
GUI = (ROOT / "app" / "gui" / "main_window.py").read_text(encoding="utf-8")
RATIO = (ROOT / "app" / "analysis" / "ratio_targeting.py").read_text(encoding="utf-8")
PIPE = (ROOT / "app" / "analysis" / "pipeline.py").read_text(encoding="utf-8")


def test_ratio_db_conversion_is_independent_of_eq_optimizer():
    assert "def default_ratio_from_target_db" in RATIO
    assert "def target_db_from_ratio" in RATIO
    assert "def optimize_ratio_eq" not in RATIO
    assert "RatioEQResult" not in RATIO
    assert "stft" not in RATIO

def test_ratio_target_allows_zero_only_for_band10_and_requires_sum_100():
    from app.analysis.ratio_targeting import validate_ratio_target
    ok = validate_ratio_target([10.0] * 10)
    assert len(ok) == 10 and np.isclose(np.sum(ok), 100.0)
    band10_zero = validate_ratio_target([100.0 / 9.0] * 9 + [0.0])
    assert band10_zero[-1] == 0.0 and np.isclose(np.sum(band10_zero), 100.0)
    try:
        validate_ratio_target([10.0] * 9 + [9.0])
    except ValueError:
        pass
    else:
        raise AssertionError("sum != 100 must be rejected")
    try:
        validate_ratio_target([0.0] + [100.0 / 9.0] * 9)
    except ValueError:
        pass
    else:
        raise AssertionError("zero in BAND1 must be rejected")



def test_ratio_reference_editor_remains_but_ratio_eq_result_feature_is_removed():
    assert '比率リファレンス設定' in GUI
    assert '目標比率へEQ調整' not in GUI
    assert 'class RatioReferencePage' in GUI
    assert 'class RatioEQDialog' not in GUI
    assert 'class RatioEQWorker' not in GUI
    assert 'def start_ratio_eq' not in GUI
    assert 'RATIO TARGET EQ' not in GUI
    assert 'ratio_target_percent' not in GUI

def test_ratio_reference_gui_allows_zero_only_for_band10():
    assert "i < 9 and v == 0.0" in GUI


def test_ratio_percent_to_db_round_trip_preserves_selected_reference_baseline():
    from app.analysis.ratio_targeting import default_ratio_from_target_db, target_db_from_ratio
    reference = np.array([5.0, 7.5, 3.75, 3.0, 2.5, 2.0, 1.25, -0.25, -1.0, -23.75])
    pct = default_ratio_from_target_db(reference)
    recovered = target_db_from_ratio(pct, reference)
    assert np.allclose(recovered, reference, atol=1e-10)
    changed = pct.copy()
    changed[0] *= 1.2
    changed[1] *= 0.8
    changed = changed / changed.sum() * 100.0
    converted = target_db_from_ratio(changed, reference)
    assert np.isclose(np.mean(converted), np.mean(reference), atol=1e-10)
    assert np.allclose(default_ratio_from_target_db(converted), changed, atol=1e-8)


def test_ratio_page_uses_active_reference_and_saves_target_db():
    assert 'default_ratio_from_target_db(data.get("target_db",[]))' in GUI
    assert 'target_db_from_ratio(effective, data.get("target_db",[]))' in GUI
    assert 'reference_precise_values' in GUI
    assert 'Confirming the unchanged rounded display' in GUI
    assert 'config_path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\\n",encoding="utf-8")' in GUI
    assert 'def _current_ratio_target(self):' in GUI
