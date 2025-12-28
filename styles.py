C = {
    'bg_win':    '#1E1E1E',
    'bg_panel':  '#252526',
    'text':      '#E0E0E0',
    'text_dim':  '#808080',
    'accent':    '#00BCD4',
    'border':    '#3E3E42',
    'input':     '#3C3C3C',
    'btn':       '#333333',
    'btn_h':     '#444444'
}

STYLESHEET = f"""
QMainWindow {{ background-color: {C['bg_win']}; }}
QFrame#Panel {{ background-color: {C['bg_panel']}; border-left: 1px solid {C['border']}; }}
QLabel {{ color: {C['text']}; font-family: 'Segoe UI', sans-serif; font-size: 13px; }}
QLabel#SectionHeader {{ color: {C['text_dim']}; font-weight: bold; font-size: 11px; text-transform: uppercase; margin-top: 15px; }}

QSlider::groove:horizontal {{ border: 1px solid {C['border']}; height: 4px; background: #2D2D30; border-radius: 2px; }}
QSlider::handle:horizontal {{ background: #D4D4D4; width: 14px; height: 14px; margin: -6px 0; border-radius: 7px; }}
QSlider::sub-page:horizontal {{ background: {C['accent']}; }}

QDoubleSpinBox {{ background-color: {C['input']}; color: {C['text']}; border: 1px solid {C['border']}; border-radius: 3px; padding: 2px; }}
QPushButton {{ background-color: {C['btn']}; color: {C['text']}; border: 1px solid {C['border']}; padding: 8px; border-radius: 4px; font-weight: 600; }}
QPushButton:hover {{ background-color: {C['btn_h']}; }}
QPushButton#PrimaryBtn {{ background-color: {C['accent']}; color: #1E1E1E; border: none; }}
"""
