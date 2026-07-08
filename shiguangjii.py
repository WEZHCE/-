import sys
from datetime import datetime
from PyQt5.QtCore import (
    Qt, QTimer, QPropertyAnimation, pyqtProperty,
    QEasingCurve, QDateTime, QTimeZone, QByteArray
)
from PyQt5.QtGui import QFont, QColor, QLinearGradient, QFontDatabase
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QSlider, QPushButton, QListWidget, QProgressBar, QFrame
)

TZ_CN_NAMES = {
    "Asia/Beijing(UTC+8)": "中国标准时间",
    "Asia/Shanghai(UTC+8)": "中国标准时间",   
    "Asia/Taipei(UTC+8)": "台北时间",
    "Asia/Tokyo(UTC+9)": "日本标准时间",
    "America/New_York(UTC-5)": "美国东部时间",
    "America/Chicago(UTC-6)": "美国中部时间",
    "America/Denver(UTC-7)": "美国山地时间",
    "America/Los_Angeles(UTC-8)": "美国太平洋时间",
    "Europe/London(UTC+0)": "格林威治标准时间",
    "Europe/Berlin(UTC+1)": "欧洲中部时间",
    "Europe/Moscow(UTC+3)": "莫斯科时间",
    "Australia/Sydney(UTC+10)": "澳大利亚东部标准时间",
    "Pacific/Auckland(UTC+12)": "新西兰时间",
    "UTC": "协调世界时",
}

class TimeMachine(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("时间穿越机")
        self.setGeometry(200, 200, 480, 500)

        self.is_traveling = False
        self.duration = 5
        self.logs = []

        central = QWidget()
        self.setCentralWidget(central)
        self.layout = QVBoxLayout(central)
        self.layout.setSpacing(6)
        self.layout.setContentsMargins(12, 12, 12, 12)

        # 应用冷色系深色主题
        self._apply_modern_cold_style()

        # 1. 时间显示区
        self.time_label = QLabel()
        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setFont(QFont("Consolas", 28, QFont.Bold))
        self.time_label.setObjectName("mainTime")
        self.layout.addWidget(self.time_label)

        self.tz_label = QLabel()
        self.tz_label.setAlignment(Qt.AlignCenter)
        self.tz_label.setFont(QFont("Consolas", 10))
        self.tz_label.setObjectName("tzInfo")
        self.layout.addWidget(self.tz_label)

        # 2. 进度条区
        progress_frame = QFrame()
        progress_layout = QVBoxLayout(progress_frame)
        progress_layout.setSpacing(3)

        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(True)
        self.progress_bar.setFixedHeight(22)
        self._update_progress_style(0)
        progress_layout.addWidget(self.progress_bar)

        self.status_label = QLabel("就绪")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setFont(QFont("Consolas", 9))
        progress_layout.addWidget(self.status_label)

        self.layout.addWidget(progress_frame)

        # 3. 控制区
        control_frame = QFrame()
        control_layout = QVBoxLayout(control_frame)
        control_layout.setSpacing(6)

        slider_layout = QHBoxLayout()
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(1, 60)
        self.slider.setValue(self.duration)
        self.slider.setTickInterval(1)
        self.slider.setPageStep(5)
        self.slider.valueChanged.connect(self._on_slider_changed)
        slider_layout.addWidget(self.slider)

        self.slider_value_label = QLabel(f"{self.duration} 秒")
        self.slider_value_label.setFont(QFont("Consolas", 9))
        self.slider_value_label.setFixedWidth(50)
        slider_layout.addWidget(self.slider_value_label)
        control_layout.addLayout(slider_layout)

        btn_layout = QHBoxLayout()
        self.start_btn = QPushButton("开始穿越")
        self.start_btn.setObjectName("startBtn")
        self.start_btn.clicked.connect(self.start_travel)
        btn_layout.addWidget(self.start_btn)

        self.reset_btn = QPushButton("重置")
        self.reset_btn.setObjectName("resetBtn")
        self.reset_btn.clicked.connect(self.reset_all)
        btn_layout.addWidget(self.reset_btn)
        control_layout.addLayout(btn_layout)

        self.layout.addWidget(control_frame)

        # 4. 日志区
        self.log_list = QListWidget()
        self.log_list.setMinimumHeight(100)
        self.log_list.setMaximumHeight(150)
        self._update_log_display()
        self.layout.addWidget(self.log_list)

        # 时间更新定时器
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
        self.update_time()

        # 进度动画
        self.animation = QPropertyAnimation(self, b"progress_value")
        self.animation.setEasingCurve(QEasingCurve.InOutQuad)
        self.animation.finished.connect(self._on_animation_finished)

        # 闪光效果
        self.flash_overlay = QLabel(self)
        self.flash_overlay.setObjectName("flash")
        self.flash_overlay.setStyleSheet("background-color: rgba(56, 189, 248, 0.25);")
        self.flash_overlay.setGeometry(0, 0, self.width(), self.height())
        self.flash_overlay.hide()
        self.flash_timer = QTimer(self)
        self.flash_timer.setSingleShot(True)
        self.flash_timer.timeout.connect(self.flash_overlay.hide)

    # ---------- 进度动画属性 ----------
    _progress_value = 0

    def get_progress_value(self):
        return self._progress_value

    def set_progress_value(self, val):
        self._progress_value = val
        self.progress_bar.setValue(int(val))
        self._update_progress_style(int(val))
        if not self.is_traveling:
            return
        if val < 100:
            self.status_label.setText(f"穿越中 {int(val)}%")
        else:
            self.status_label.setText("穿越完成 ✓")

    progress_value = pyqtProperty(float, get_progress_value, set_progress_value)

    def _update_progress_style(self, value):
        self.progress_bar.setStyleSheet("""
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #38bdf8,
                    stop:0.5 #6366f1,
                    stop:1 #a78bfa);
                border-radius: 4px;
            }
        """)

    # ---------- 时间与时区更新（修改为指定样式） ----------
    def update_time(self):
        now = QDateTime.currentDateTime()
        self.time_label.setText(now.toString("hh:mm:ss"))

        tz = now.timeZone()
        if tz.isValid():
            iana_id = tz.id()
            if isinstance(iana_id, QByteArray):
                iana_id = iana_id.data().decode()
            # 计算 UTC 偏移（以秒为单位）
            offset_secs = tz.offsetFromUtc(now)
            hours = offset_secs // 3600
            minutes = (offset_secs % 3600) // 60
            sign = "+" if offset_secs >= 0 else ""
            # 构造偏移字符串（按您的要求使用“UTF”）
            if minutes == 0:
                offset_str = f"UTF{sign}{hours}"
            else:
                offset_str = f"UTF{sign}{hours}:{minutes:02d}"
            # 最终键格式："IANA名称(UTF偏移)"
            key = f"{iana_id}({offset_str})"
            # 查找中文名
            cn_name = TZ_CN_NAMES.get(key)
            if cn_name:
                display = f"{key}: {cn_name}"
            else:
                display = key
            self.tz_label.setText(display)
        else:
            self.tz_label.setText("UTC")

    # ---------- 滑块 ----------
    def _on_slider_changed(self, value):
        self.duration = value
        self.slider_value_label.setText(f"{value} 秒")

    # ---------- 核心操作 ----------
    def start_travel(self):
        if self.is_traveling:
            return
        self.is_traveling = True
        self.start_btn.setEnabled(False)
        self.reset_btn.setEnabled(False)
        self.slider.setEnabled(False)

        self.animation.setStartValue(0)
        self.animation.setEndValue(100)
        self.animation.setDuration(self.duration * 1000)
        self.animation.start()

    def _on_animation_finished(self):
        now_str = QDateTime.currentDateTime().toString("hh:mm:ss")
        log_entry = f"{now_str} +{self.duration}s"
        self.logs.insert(0, log_entry)
        if len(self.logs) > 10:
            self.logs.pop()
        self._update_log_display()

        self._flash_effect()

        self.is_traveling = False
        self.start_btn.setEnabled(True)
        self.reset_btn.setEnabled(True)
        self.slider.setEnabled(True)

    def _flash_effect(self):
        self.flash_overlay.setGeometry(0, 0, self.width(), self.height())
        self.flash_overlay.show()
        self.flash_timer.start(500)

    def reset_all(self):
        if self.is_traveling:
            return
        self.animation.stop()
        self.progress_bar.setValue(0)
        self._update_progress_style(0)
        self.status_label.setText("就绪")
        self.logs.clear()
        self._update_log_display()
        self._progress_value = 0

    def _update_log_display(self):
        self.log_list.clear()
        if not self.logs:
            self.log_list.addItem("暂无穿越记录")
        else:
            for entry in self.logs:
                self.log_list.addItem(entry)

    # ---------- 键盘快捷键 ----------
    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Space:
            self.start_travel()
        elif event.key() == Qt.Key_R:
            self.reset_all()
        else:
            super().keyPressEvent(event)

    def resizeEvent(self, event):
        self.flash_overlay.setGeometry(0, 0, self.width(), self.height())
        super().resizeEvent(event)

    # ---------- 冷色系样式 ----------
    def _apply_modern_cold_style(self):
        self.setStyleSheet("""
            QMainWindow {
                background-color: #0f172a;
            }
            QLabel#mainTime {
                color: #38bdf8;
                font-weight: bold;
            }
            QLabel#tzInfo {
                color: #93c5fd;
            }
            QLabel {
                color: #e2e8f0;
            }
            QPushButton#startBtn {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #2563eb, stop:1 #3b82f6);
                color: #ffffff;
                border: none;
                padding: 6px 16px;
                border-radius: 6px;
                font-weight: bold;
            }
            QPushButton#startBtn:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #3b82f6, stop:1 #60a5fa);
            }
            QPushButton#startBtn:disabled {
                background: #475569;
                color: #94a3b8;
            }
            QPushButton#resetBtn {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #475569, stop:1 #64748b);
                color: #f1f5f9;
                border: none;
                padding: 6px 16px;
                border-radius: 6px;
                font-weight: bold;
            }
            QPushButton#resetBtn:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #64748b, stop:1 #94a3b8);
            }
            QPushButton#resetBtn:disabled {
                background: #334155;
                color: #64748b;
            }
            QSlider::groove:horizontal {
                height: 5px;
                background: #334155;
                border-radius: 2px;
            }
            QSlider::handle:horizontal {
                background: #38bdf8;
                width: 16px;
                height: 16px;
                margin: -5px 0;
                border-radius: 8px;
            }
            QSlider::sub-page:horizontal {
                background: #38bdf8;
                border-radius: 2px;
            }
            QProgressBar {
                background: #1e293b;
                border: 1px solid #334155;
                border-radius: 5px;
                text-align: center;
                color: #f8fafc;
                font-weight: bold;
                font-size: 9pt;
            }
            QProgressBar::chunk {
                border-radius: 4px;
            }
            QListWidget {
                background-color: #1e293b;
                color: #e2e8f0;
                border: 1px solid #334155;
                border-radius: 6px;
                font-family: 'Consolas', 'Courier New', monospace;
                font-size: 9pt;
            }
            QListWidget::item {
                padding: 4px;
            }
        """)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    font = QFontDatabase().font("Consolas", "Normal", 10)
    if font.family() != "Consolas":
        font = QFont("Courier New", 10)
    app.setFont(font)
    window = TimeMachine()
    window.show()
    sys.exit(app.exec_())