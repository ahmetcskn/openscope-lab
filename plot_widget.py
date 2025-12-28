import numpy as np
import csv
import matplotlib
matplotlib.use('qtagg')
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from styles import C

class LissajousCanvas(FigureCanvas):
    def __init__(self, parent=None):
        self.fig = Figure(facecolor=C['bg_win'], dpi=100)
        self.ax = self.fig.add_subplot(111)
        super().__init__(self.fig)
        self.setParent(parent)
        
        self.ax.set_facecolor(C['bg_win'])
        self.line, = self.ax.plot([], [], lw=1.5, color=C['accent'])
        self.marker, = self.ax.plot([], [], 'o', color='#FF1744', markersize=8, zorder=10, visible=False)
        self.wave_x, = self.ax.plot([], [], lw=1.5, color='#FF5252', visible=False)
        self.wave_y, = self.ax.plot([], [], lw=1.5, color='#448AFF', visible=False)
        
        self.show_grid = True
        self.current_mode = "Lissajous (XY)"
        self.t_static = np.linspace(0, 10 * np.pi, 2000)
        self.format_axes()

    def format_axes(self):
        if self.current_mode == "Lissajous (XY)":
            self.ax.set_aspect('equal')
            self.ax.set_xlim(-1.2, 1.2)
            self.ax.set_ylim(-1.2, 1.2)
        else:
            self.ax.set_aspect('auto')
            self.ax.set_xlim(0, 10 * np.pi)
            self.ax.set_ylim(-1.5, 1.5)
        
        self.ax.grid(self.show_grid, color='#333333')
        for spine in self.ax.spines.values():
            spine.set_edgecolor('#333333')
        self.ax.tick_params(colors='gray')

    def toggle_grid(self, state):
        """Toggles the visibility of the grid lines."""
        self.show_grid = state
        self.format_axes()
        self.draw_idle()

    def update_plot(self, params):
        fa, fb = params['freq_a'], params['freq_b']
        aa, ab = params['amp_a'], params['amp_b']
        ph, lw, clr = params['phase'], params['lw'], params['color']

        if self.current_mode == "Lissajous (XY)":
            x = aa * np.sin(fa * self.t_static + ph)
            y = ab * np.sin(fb * self.t_static)
            self.line.set_data(x, y)
            self.line.set_color(clr)
            self.line.set_linewidth(lw)
            self.line.set_visible(True)
            self.wave_x.set_visible(False)
            self.wave_y.set_visible(False)
        else:
            x = aa * np.sin(fa * self.t_static + ph)
            y = ab * np.sin(fb * self.t_static)
            self.wave_x.set_data(self.t_static, x)
            self.wave_y.set_data(self.t_static, y)
            self.line.set_visible(False)
            self.wave_x.set_visible(True)
            self.wave_y.set_visible(True)
        self.draw_idle()

    def set_marker_at_time(self, t, params):
        if self.current_mode != "Lissajous (XY)": return
        mx = params['amp_a'] * np.sin(params['freq_a'] * t + params['phase'])
        my = params['amp_b'] * np.sin(params['freq_b'] * t)
        self.marker.set_data([mx], [my])
        self.marker.set_visible(True)
        self.draw_idle()

    def set_view_mode(self, mode):
        self.current_mode = mode
        self.format_axes()
        if mode != "Lissajous (XY)": self.marker.set_visible(False)

    def save_csv(self, path):
        if not path: return
        with open(path, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Time', 'Ch_A', 'Ch_B'])
            for t in self.t_static:
                # Actual logic would go here, using 1.0 as placeholder
                writer.writerow([t, 1.0, 1.0])
