"""
โมดูลสำหรับ UI Components
"""
from PyQt6.QtWidgets import (
    QFrame, QVBoxLayout, QHBoxLayout, QLabel, 
    QComboBox, QPushButton, QLineEdit, QSpinBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from ui_styles import get_icon


class BannerWidget(QFrame):
    """แบนเนอร์หัวข้อโปรแกรม"""
    
    def __init__(self, graph, parent=None):
        super().__init__(parent)
        self.graph = graph
        self.setup_ui()
    
    def setup_ui(self):
        """สร้าง UI ของแบนเนอร์"""
        self.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #667eea, stop:1 #764ba2);
                border-radius: 15px;
                padding: 35px 25px;
            }
        """)
        
        layout = QVBoxLayout()
        layout.setSpacing(8)
        self.setLayout(layout)
        
        title = QLabel("โปรแกรมคำนวณเส้นทางที่สั้นที่สุด")
        title_font = QFont()
        title_font.setPointSize(28)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: white; background: transparent; padding: 8px;")
        layout.addWidget(title)
        
        subtitle = QLabel("Dijkstra's Algorithm - Shortest Path Finder")
        subtitle_font = QFont()
        subtitle_font.setPointSize(14)
        subtitle.setFont(subtitle_font)
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color: rgba(255, 255, 255, 0.95); background: transparent;")
        layout.addWidget(subtitle)
    
    def update_stats(self):
        """อัปเดตสถิติ (ไม่ใช้แล้ว)"""
        pass


class RouteCalculatorCard(QFrame):
    """การ์ดสำหรับคำนวณเส้นทาง"""
    
    def __init__(self, graph, calculate_callback, parent=None):
        super().__init__(parent)
        self.graph = graph
        self.calculate_callback = calculate_callback
        self.setup_ui()
    
    def setup_ui(self):
        """สร้าง UI ของการ์ด"""
        self.setStyleSheet("""
            QFrame {
                background: white;
                border: 1px solid #e0e6ed;
                border-radius: 10px;
                padding: 12px;
            }
        """)
        
        layout = QVBoxLayout()
        layout.setSpacing(8)
        self.setLayout(layout)
        
        # หัวข้อ
        title = QLabel("คำนวณเส้นทาง")
        title.setStyleSheet("font-size: 12pt; font-weight: bold; color: #667eea; padding-bottom: 5px;")
        layout.addWidget(title)
        
        # Grid
        grid = QHBoxLayout()
        grid.setSpacing(12)
        
        # จาก
        from_container = QVBoxLayout()
        from_container.setSpacing(6)
        
        from_label = QLabel("จาก:")
        from_label.setStyleSheet("font-weight: bold; color: #667eea; font-size: 10pt;")
        from_container.addWidget(from_label)
        
        self.start_combo = QComboBox()
        self.start_combo.addItems(self.graph.get_nodes())
        self.start_combo.setMinimumHeight(36)
        self.start_combo.setStyleSheet(self._get_combo_style("#667eea"))
        from_container.addWidget(self.start_combo)
        grid.addLayout(from_container, 2)
        
        # ลูกศร
        arrow = QLabel("→")
        arrow.setStyleSheet("font-size: 24pt; color: #764ba2;")
        arrow.setAlignment(Qt.AlignmentFlag.AlignCenter)
        grid.addWidget(arrow, 0)
        
        # ไป
        to_container = QVBoxLayout()
        to_container.setSpacing(6)
        
        to_label = QLabel("ไป:")
        to_label.setStyleSheet("font-weight: bold; color: #764ba2; font-size: 10pt;")
        to_container.addWidget(to_label)
        
        self.end_combo = QComboBox()
        self.end_combo.addItems(self.graph.get_nodes())
        self.end_combo.setCurrentIndex(len(self.graph.get_nodes()) - 1)
        self.end_combo.setMinimumHeight(36)
        self.end_combo.setStyleSheet(self._get_combo_style("#764ba2"))
        to_container.addWidget(self.end_combo)
        grid.addLayout(to_container, 2)
        
        # ปุ่ม
        calc_container = QVBoxLayout()
        calc_container.setSpacing(6)
        calc_container.addWidget(QLabel(" "))
        
        self.calc_button = QPushButton("คำนวณ")
        self.calc_button.clicked.connect(self.calculate_callback)
        self.calc_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.calc_button.setMinimumHeight(36)
        self.calc_button.setMinimumWidth(80)
        self.calc_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #667eea, stop:1 #764ba2);
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                font-size: 11pt;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #764ba2, stop:1 #667eea);
            }
        """)
        calc_container.addWidget(self.calc_button)
        grid.addLayout(calc_container, 1)
        
        layout.addLayout(grid)
    
    def _get_combo_style(self, color):
        """สร้าง stylesheet สำหรับ ComboBox"""
        return f"""
            QComboBox {{
                background: #f8f9fa;
                border: 2px solid #e0e6ed;
                border-radius: 8px;
                padding: 8px 12px;
                font-size: 10pt;
            }}
            QComboBox:hover {{
                border: 2px solid {color};
                background: white;
            }}
            QComboBox:focus {{
                border: 2px solid {color};
                background: white;
            }}
        """
    
    def update_nodes(self):
        """อัปเดตรายการโหนด"""
        current_start = self.start_combo.currentText()
        current_end = self.end_combo.currentText()
        
        nodes = self.graph.get_nodes()
        
        self.start_combo.clear()
        self.start_combo.addItems(nodes)
        
        self.end_combo.clear()
        self.end_combo.addItems(nodes)
        
        if current_start in nodes:
            self.start_combo.setCurrentText(current_start)
        if current_end in nodes:
            self.end_combo.setCurrentText(current_end)


class AddRouteCard(QFrame):
    """การ์ดสำหรับเพิ่มเส้นทาง"""
    
    def __init__(self, add_callback, reset_callback, parent=None):
        super().__init__(parent)
        self.add_callback = add_callback
        self.reset_callback = reset_callback
        self.setup_ui()
    
    def setup_ui(self):
        """สร้าง UI ของการ์ด"""
        self.setStyleSheet("""
            QFrame {
                background: white;
                border: 1px solid #e0e6ed;
                border-radius: 10px;
                padding: 12px;
            }
        """)
        
        layout = QVBoxLayout()
        layout.setSpacing(10)
        self.setLayout(layout)
        
        # หัวข้อ
        title = QLabel("เพิ่มเส้นทางใหม่")
        title.setStyleSheet("font-size: 12pt; font-weight: bold; color: #4facfe; padding-bottom: 5px;")
        layout.addWidget(title)
        
        # Grid
        grid = QHBoxLayout()
        grid.setSpacing(12)
        
        # จาก
        from_container = QVBoxLayout()
        from_container.setSpacing(6)
        
        from_label = QLabel("จาก:")
        from_label.setStyleSheet("font-weight: bold; color: #4facfe; font-size: 10pt;")
        from_container.addWidget(from_label)
        
        self.add_from_input = QLineEdit()
        self.add_from_input.setPlaceholderText("ชื่อเมือง/โหนด")
        self.add_from_input.setMinimumHeight(36)
        self.add_from_input.setStyleSheet(self._get_input_style("#4facfe"))
        from_container.addWidget(self.add_from_input)
        grid.addLayout(from_container, 2)
        
        # ไป
        to_container = QVBoxLayout()
        to_container.setSpacing(6)
        
        to_label = QLabel("ไป:")
        to_label.setStyleSheet("font-weight: bold; color: #00f2fe; font-size: 10pt;")
        to_container.addWidget(to_label)
        
        self.add_to_input = QLineEdit()
        self.add_to_input.setPlaceholderText("ชื่อเมือง/โหนด")
        self.add_to_input.setMinimumHeight(36)
        self.add_to_input.setStyleSheet(self._get_input_style("#00f2fe"))
        to_container.addWidget(self.add_to_input)
        grid.addLayout(to_container, 2)
        
        # ระยะทาง
        distance_container = QVBoxLayout()
        distance_container.setSpacing(6)
        
        distance_label = QLabel("ระยะทาง:")
        distance_label.setStyleSheet("font-weight: bold; color: #f093fb; font-size: 10pt;")
        distance_container.addWidget(distance_label)
        
        self.add_distance_input = QSpinBox()
        self.add_distance_input.setMinimum(1)
        self.add_distance_input.setMaximum(9999)
        self.add_distance_input.setValue(50)
        self.add_distance_input.setSuffix(" กม.")
        self.add_distance_input.setMinimumHeight(36)
        self.add_distance_input.setStyleSheet(self._get_input_style("#f093fb"))
        distance_container.addWidget(self.add_distance_input)
        grid.addLayout(distance_container, 1)
        
        # ปุ่ม
        buttons_container = QVBoxLayout()
        buttons_container.setSpacing(6)
        buttons_container.addWidget(QLabel(" "))
        
        buttons_row = QHBoxLayout()
        buttons_row.setSpacing(8)
        
        self.add_button = QPushButton("เพิ่ม")
        self.add_button.clicked.connect(self.add_callback)
        self.add_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.add_button.setMinimumHeight(36)
        self.add_button.setMinimumWidth(65)
        self.add_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #4facfe, stop:1 #00f2fe);
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                font-size: 11pt;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #00f2fe, stop:1 #4facfe);
            }
        """)
        buttons_row.addWidget(self.add_button)
        
        self.reset_button = QPushButton("รีเซ็ต")
        self.reset_button.clicked.connect(self.reset_callback)
        self.reset_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.reset_button.setMinimumHeight(36)
        self.reset_button.setMinimumWidth(65)
        self.reset_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #f093fb, stop:1 #f5576c);
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                font-size: 11pt;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #f5576c, stop:1 #f093fb);
            }
        """)
        buttons_row.addWidget(self.reset_button)
        
        buttons_container.addLayout(buttons_row)
        grid.addLayout(buttons_container, 1)
        
        layout.addLayout(grid)
    
    def _get_input_style(self, color):
        """สร้าง stylesheet สำหรับ input"""
        return f"""
            QLineEdit, QSpinBox {{
                background: #f8f9fa;
                border: 2px solid #e0e6ed;
                border-radius: 8px;
                padding: 8px 12px;
                font-size: 10pt;
            }}
            QLineEdit:hover, QSpinBox:hover {{
                border: 2px solid {color};
                background: white;
            }}
            QLineEdit:focus, QSpinBox:focus {{
                border: 2px solid {color};
                background: white;
            }}
        """
    
    def clear_inputs(self):
        """ล้างข้อมูลในฟอร์ม"""
        self.add_from_input.clear()
        self.add_to_input.clear()
        self.add_distance_input.setValue(50)
