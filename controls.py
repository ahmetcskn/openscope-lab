from PyQt6.QtWidgets import (
    QFrame, QVBoxLayout, QHBoxLayout, QLabel, QSlider, QDoubleSpinBox, 
    QPushButton, QColorDialog, QSpacerItem, QSizePolicy, QGridLayout, QGroupBox, QComboBox, QCheckBox
)
from PyQt6.QtCore import Qt, pyqtSignal, QLocale
from PyQt6.QtGui import QColor
import numpy as np
from styles import C

class ControlPanel(QFrame):
    paramsChanged = pyqtSignal(dict)
    gridToggled = pyqtSignal(bool)
    animToggled = pyqtSignal(bool)
    viewModeChanged = pyqtSignal(str)
    saveImgRequested = pyqtSignal()
    saveCsvRequested = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("Panel")
        self.setFixedWidth(340)
        
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(20, 20, 20, 20)
        self.layout.setSpacing(12)

        self.ctrl_widgets = {}
        self.params = {
            'freq_a': 3.0, 'freq_b': 4.0,
            'amp_a': 0.80, 'amp_b': 0.80,
            'phase': 0.0, 'lw': 1.5,
            'color': C['accent']
        }
        self.setup_ui()

    def setup_ui(self):
        self.layout.addWidget(QLabel("SIGNAL PARAMETERS", objectName="SectionHeader"))
        self.add_float_ctrl("Frequency (a)", 0.0, 500.0, self.params['freq_a'], 'freq_a', slider_step=1.0, decimals=4, slider_max=20.0)
        self.add_float_ctrl("Frequency (b)", 0.0, 500.0, self.params['freq_b'], 'freq_b', slider_step=1.0, decimals=4, slider_max=20.0)
        self.add_float_ctrl("Amplitude (A)", 0.0, 5.0, self.params['amp_a'], 'amp_a', slider_step=0.1, decimals=2)
        self.add_float_ctrl("Amplitude (B)", 0.0, 5.0, self.params['amp_b'], 'amp_b', slider_step=0.1, decimals=2)
        
        self.layout.addWidget(QLabel("PHASE CONTROL", objectName="SectionHeader"))
        self.add_float_ctrl("Phase (rad)", 0.0, 10.0, self.params['phase'], 'phase', slider_step=0.1, decimals=3)

        preset_grid = QGridLayout()
        for i, angle in enumerate([0, 30, 45, 60, 90, 120, 135, 150, 180]):
            btn = QPushButton(f"{angle}°")
            btn.setFixedSize(65, 30)
            btn.clicked.connect(lambda checked, a=angle: self.set_phase_from_preset(a))
            preset_grid.addWidget(btn, i//3, i%3)
        self.layout.addLayout(preset_grid)

        self.layout.addWidget(QLabel("APPEARANCE & MODE", objectName="SectionHeader"))
        self.combo_mode = QComboBox()
        self.combo_mode.addItems(["Lissajous (XY)", "Waveforms (Time)"])
        self.combo_mode.currentTextChanged.connect(self.viewModeChanged.emit)
        self.layout.addWidget(self.combo_mode)

        self.add_float_ctrl("Stroke", 0.1, 10.0, self.params['lw'], 'lw', slider_step=0.5, decimals=1)
        
        self.chk_anim = QCheckBox("Show Moving Point")
        self.chk_anim.toggled.connect(self.animToggled.emit)
        self.layout.addWidget(self.chk_anim)
        
        h_btn = QHBoxLayout()
        self.btn_color = QPushButton("Color")
        self.btn_color.clicked.connect(self.choose_color)
        h_btn.addWidget(self.btn_color)

        btn_grid = QPushButton("GRID")
        btn_grid.setCheckable(True)
        btn_grid.setChecked(True)
        btn_grid.toggled.connect(self.gridToggled.emit)
        h_btn.addWidget(btn_grid)
        self.layout.addLayout(h_btn)
        
        self.layout.addStretch()

        self.layout.addWidget(QLabel("DATA & EXPORT", objectName="SectionHeader"))
        btn_csv = QPushButton("Save Data (.csv)")
        btn_csv.clicked.connect(self.saveCsvRequested.emit)
        self.layout.addWidget(btn_csv)

        btn_save = QPushButton("Save Plot (.png)")
        btn_save.setObjectName("PrimaryBtn")
        btn_save.clicked.connect(self.saveImgRequested.emit)
        self.layout.addWidget(btn_save)

    def add_float_ctrl(self, label, min_v, max_v, init_v, key, slider_step=1.0, decimals=2, slider_max=None):
        row = QHBoxLayout()
        lbl = QLabel(label)
        lbl.setFixedWidth(100)
        row.addWidget(lbl)
        
        eff_slider_max = slider_max if slider_max is not None else max_v
        factor = 1 if slider_step >= 1 else int(1/slider_step)
        
        slider = QSlider(Qt.Orientation.Horizontal)
        slider.setRange(int(min_v * factor), int(eff_slider_max * factor))
        slider.setValue(int(init_v * factor))

        spin = QDoubleSpinBox()
        spin.setLocale(QLocale(QLocale.Language.English, QLocale.Country.UnitedStates))
        spin.setRange(min_v, max_v)
        spin.setDecimals(decimals)
        spin.setValue(init_v)
        spin.setFixedWidth(80)

        self.ctrl_widgets[key] = spin
        
        # Syncing Slider and Spinbox while avoiding infinite signal loops
        slider.valueChanged.connect(lambda v: spin.setValue(v / factor))
        
        def on_spin_change(val):
            self.params[key] = val
            self.paramsChanged.emit(self.params)
            slider.blockSignals(True)
            s_val = int(val * factor)
            slider.setValue(s_val if s_val <= slider.maximum() else slider.maximum())
            slider.blockSignals(False)
            
        spin.valueChanged.connect(on_spin_change)
        row.addWidget(slider)
        row.addWidget(spin)
        self.layout.addLayout(row)

    def set_phase_from_preset(self, angle_deg):
        if 'phase' in self.ctrl_widgets:
            self.ctrl_widgets['phase'].setValue(np.radians(angle_deg))

    def choose_color(self):
        c = QColorDialog.getColor(QColor(self.params['color']))
        if c.isValid():
            self.params['color'] = c.name()
            self.paramsChanged.emit(self.params)
