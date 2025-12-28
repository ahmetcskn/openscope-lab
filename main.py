import sys
import time
import numpy as np
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QHBoxLayout, QFileDialog
from PyQt6.QtCore import QTimer
from styles import STYLESHEET
from plot_widget import LissajousCanvas
from controls import ControlPanel

class LissajousApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Lissajous Studio Pro")
        self.resize(1300, 800)
        self.setStyleSheet(STYLESHEET)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QHBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)

        self.canvas = LissajousCanvas(self)
        self.panel = ControlPanel(self)
        layout.addWidget(self.canvas, stretch=1)
        layout.addWidget(self.panel)

        # High-frequency timer for smooth 144Hz animation
        self.anim_timer = QTimer()
        self.anim_timer.timeout.connect(self.on_animate_tick)
        self.start_time = 0

        self.panel.paramsChanged.connect(self.canvas.update_plot)
        self.panel.gridToggled.connect(self.canvas.toggle_grid)
        self.panel.viewModeChanged.connect(self.on_view_changed)
        self.panel.animToggled.connect(self.toggle_animation)
        self.panel.saveImgRequested.connect(self.handle_save_img)
        self.panel.saveCsvRequested.connect(self.handle_save_csv)
        
        self.canvas.update_plot(self.panel.params)

    def toggle_animation(self, start):
        if start:
            self.start_time = time.time()
            self.anim_timer.start(7) 
        else:
            self.anim_timer.stop()
            self.canvas.marker.set_visible(False)

    def on_animate_tick(self):
        # Calculating elapsed time to sync marker with frequency
        elapsed = time.time() - self.start_time
        self.canvas.set_marker_at_time(elapsed, self.panel.params)

    def on_view_changed(self, mode):
        self.canvas.set_view_mode(mode)
        self.canvas.update_plot(self.panel.params)

    def handle_save_img(self):
        path, _ = QFileDialog.getSaveFileName(self, "Save Plot", "plot.png", "*.png")
        if path: self.canvas.fig.savefig(path, dpi=300)

    def handle_save_csv(self):
        path, _ = QFileDialog.getSaveFileName(self, "Export CSV", "data.csv", "*.csv")
        if path: self.canvas.save_csv(path)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LissajousApp()
    window.show()
    sys.exit(app.exec())
