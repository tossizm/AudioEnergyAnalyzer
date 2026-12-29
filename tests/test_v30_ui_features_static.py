from pathlib import Path

ROOT = Path(__file__).parents[1]
GUI = (ROOT / 'app' / 'gui' / 'main_window.py').read_text(encoding='utf-8')


def test_font_scale_is_110_percent_of_v29():
    assert 'base.setPointSizeF(base_size*1.32)' in GUI
    assert 'startup_size=base_size*1.76' in GUI


def test_band_save_uses_current_input_values_not_global_defaults():
    assert 'maxima=[int(edit.text().strip()) for edit in self.inputs]' in GUI
    assert 'from app.analysis.spectrum import build_band_settings_payload' in GUI
    assert 'return build_band_settings_payload(maxima)' in GUI


def test_all_band_customization_buttons_are_at_bottom():
    assert 'buttons=(self.home_button,self.apply_button,self.save_settings_button,self.load_settings_button,self.default_settings_button)' in GUI
    assert 'y=h-40-button_h*len(buttons)-gap*(len(buttons)-1)' in GUI


def test_band_input_style_is_black_white_border_yellow_text():
    assert 'background:#000000;color:#FFFF00' in GUI
    assert 'border:1px solid #FFFFFF' in GUI


def test_analysis_navigation_prompt_and_save_task():
    assert '移動すると分析結果が失われます。分析データを保存しますか？' in GUI
    assert 'yes=box.addButton("YES(Y)", QMessageBox.YesRole)' in GUI
    assert 'no=box.addButton("NO(N)", QMessageBox.NoRole)' in GUI
    assert 'shortcut_y=QShortcut("Y", box)' in GUI
    assert 'shortcut_n=QShortcut("N", box)' in GUI
    assert 'if not self.save_result():' in GUI
    assert 'def save_result(self):' in GUI
    assert 'if self.current_result is None:return False' in GUI
    assert 'return True' in GUI[GUI.index('def save_result'):]


def test_metric_value_font_and_global_button_font():
    assert 'font-size:{value_font_pt:.2f}pt;' in GUI
    assert 'value_metric_pt=base_metric_pt*1.5' in GUI
    assert 'bf.setPixelSize(14)' in GUI
    assert '｜\\nTimeStamp：' in GUI
    assert 'AlignLeft|Qt.AlignVCenter' in GUI
    assert '+"｜"+' in GUI
    assert 'max_button_width=max(max_button_width,int(fm.horizontalAdvance(button.text())+28))' in GUI
    assert 'button.setFixedSize(max_button_width,max_button_height)' in GUI
    assert 'background:#ED1A3D;color:#FFFFFF' in GUI
def test_analysis_result_information_order_and_left_alignment():
    assert 'rl.addLayout(self.metrics_grid)\n        rl.addLayout(action_layout)' in GUI
    assert 'self.config_info.setAlignment(Qt.AlignLeft|Qt.AlignVCenter)' in GUI
    assert 'self.info.setAlignment(Qt.AlignLeft|Qt.AlignVCenter)' in GUI
    assert '+"｜"+' in GUI
    assert 'f"{Path(r.filename).name} ｜  {m}m{s}s ｜ Analyze : {elapsed_text} ｜\\nTimeStamp：{timestamp}"' in GUI


def test_metric_values_are_150_percent_and_units_touch_separator():
    assert 'font-size:{value_font_pt:.2f}pt;' in GUI
    assert 'value_metric_pt=base_metric_pt*1.5' in GUI
    assert 'self._metric_html("Peak",r.peak_dbfs,"dBFS",2,value_metric_pt)' in GUI
    assert 'self._metric_html("RMS",r.rms_dbfs,"dBFS",2,value_metric_pt)' in GUI
    assert 'self._metric_html("TruePeak",r.true_peak_dbtp,"dBTP",2,value_metric_pt)' in GUI
    assert 'self._metric_html("Integrated LUFS",r.integrated_lufs,"LUFS",2,value_metric_pt)' in GUI
    assert 'self._metric_html("Crest Factor",r.crest_factor_db,"dB",2,value_metric_pt)' in GUI
    assert 'self._metric_html("Overall Correlation",r.stereo_correlation,"",3,value_metric_pt)' in GUI
    assert '<span>{(" "+unit) if unit else ""}</span>' in GUI
    assert '+"｜"+' in GUI


def test_all_buttons_share_auto_fitted_14px_size():
    assert 'bf.setPixelSize(14)' in GUI
    assert 'fm.horizontalAdvance(button.text())+28' in GUI
    assert 'fm.height()+14' in GUI
    assert 'button.setFixedSize(max_button_width,max_button_height)' in GUI


def test_band_customization_positioning_defines_height_before_use():
    block = GUI[GUI.index('    def _position_all(self):'):GUI.index('    def resizeEvent(self,event):', GUI.index('    def _position_all(self):'))]
    assert 'h=self.height() or 550' in block
    assert 'y=h-40-button_h*len(buttons)-gap*(len(buttons)-1)' in block


def test_ratio_page_has_json_generation_button_and_validates_inputs():
    ratio = GUI[GUI.index("class RatioReferencePage"):GUI.index("class ProcessingProgressPage", GUI.index("class RatioReferencePage"))]
    assert 'QPushButton("リファレンスデータ(.json)生成", self)' in ratio
    assert 'self.generate_button.clicked.connect(self._generate_reference_json)' in ratio
    assert 'self.generate_button.setVisible(valid)' in ratio
    assert 'self.generate_button.setGeometry' in ratio


def test_ratio_json_generation_uses_custom_ratio_and_preserves_other_fields():
    ratio = GUI[GUI.index("class RatioReferencePage"):GUI.index("class ProcessingProgressPage", GUI.index("class RatioReferencePage"))]
    assert 'data=json.loads(source.read_text(encoding="utf-8"))' in ratio
    assert 'target_db_from_ratio(effective,data["target_db"])' in ratio
    assert 'data["target_db"]=[round(float(v),2) for v in converted]' in ratio
    assert 'data["name"]=Path(path).stem' in ratio
    assert 'from app.analysis.ratio_targeting import serialize_reference_json' in ratio
    assert 'Path(path).write_text(serialize_reference_json(data),encoding="utf-8")' in ratio
    assert 'QFileDialog.getSaveFileName' in ratio


def test_band_customization_validation_does_not_reference_ratio_page_button():
    band = GUI[GUI.index("class BandCustomizationPage"):GUI.index("class RatioReferencePage")]
    assert 'self.generate_button' not in band
    assert 'self.apply_button.setVisible(valid)' in band
