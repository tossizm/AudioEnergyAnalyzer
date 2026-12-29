from pathlib import Path

ROOT = Path(__file__).parents[1]
GUI = (ROOT / "app" / "gui" / "main_window.py").read_text(encoding="utf-8")


def test_metric_values_use_explicit_point_size_at_150_percent():
    assert "value_metric_pt=base_metric_pt*1.5" in GUI
    assert 'font-size:{value_font_pt:.2f}pt' in GUI
    assert "font-size:150%" not in GUI


def test_all_six_metric_values_receive_the_scaled_font_size():
    assert '_metric_html("Peak",r.peak_dbfs,"dBFS",2,value_metric_pt)' in GUI
    assert '_metric_html("RMS",r.rms_dbfs,"dBFS",2,value_metric_pt)' in GUI
    assert '_metric_html("TruePeak",r.true_peak_dbtp,"dBTP",2,value_metric_pt)' in GUI
    assert '_metric_html("Integrated LUFS",r.integrated_lufs,"LUFS",2,value_metric_pt)' in GUI
    assert '_metric_html("Crest Factor",r.crest_factor_db,"dB",2,value_metric_pt)' in GUI
    assert '_metric_html("Overall Correlation",r.stereo_correlation,"",3,value_metric_pt)' in GUI
