"""
โมดูลสำหรับจัดการ UI Styles และ Icons
"""

# Modern Color Palette
COLORS = {
    'primary': '#667eea',
    'secondary': '#764ba2',
    'success': '#4facfe',
    'info': '#00f2fe',
    'warning': '#f093fb',
    'danger': '#f5576c',
    'light': '#f5f7fa',
    'dark': '#2c3e50',
    'white': '#ffffff',
    'gray': '#e0e6ed',
}


def get_main_stylesheet():
    """ส่งคืน stylesheet หลักสำหรับแอปพลิเคชัน"""
    return """
        QMainWindow {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 #f5f7fa, stop:1 #c3cfe2);
        }
        
        QWidget {
            font-family: 'Itim', 'Segoe UI', 'Tahoma', 'Arial', sans-serif;
            font-size: 11pt;
        }
        
        QLabel {
            color: #2c3e50;
            font-weight: 500;
        }
        
        QGroupBox {
            background-color: white;
            border: 2px solid #e0e6ed;
            border-radius: 12px;
            margin-top: 12px;
            padding: 15px;
            font-weight: bold;
            color: #34495e;
            font-size: 12pt;
        }
        
        QGroupBox::title {
            subcontrol-origin: margin;
            subcontrol-position: top left;
            padding: 5px 15px;
            background-color: white;
            border-radius: 6px;
            color: #2c3e50;
        }
        
        QPushButton {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #667eea, stop:1 #764ba2);
            color: white;
            border: none;
            border-radius: 10px;
            padding: 12px 24px;
            font-weight: bold;
            font-size: 11pt;
            min-width: 130px;
        }
        
        QPushButton:hover {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #764ba2, stop:1 #667eea);
        }
        
        QPushButton:pressed {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #5a4d8a, stop:1 #4a5fc1);
        }
        
        QPushButton:disabled {
            background: #bdc3c7;
            color: #7f8c8d;
        }
        
        QPushButton#resetButton {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #f093fb, stop:1 #f5576c);
        }
        
        QPushButton#resetButton:hover {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #f5576c, stop:1 #f093fb);
        }
        
        QPushButton#addButton {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #4facfe, stop:1 #00f2fe);
        }
        
        QPushButton#addButton:hover {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #00f2fe, stop:1 #4facfe);
        }
        
        QComboBox {
            background-color: white;
            border: 2px solid #e0e6ed;
            border-radius: 8px;
            padding: 10px 15px;
            min-width: 150px;
            color: #2c3e50;
        }
        
        QComboBox:hover {
            border: 2px solid #667eea;
        }
        
        QComboBox:focus {
            border: 2px solid #764ba2;
        }
        
        QComboBox::drop-down {
            border: none;
            width: 35px;
        }
        
        QComboBox::down-arrow {
            image: none;
            border-left: 6px solid transparent;
            border-right: 6px solid transparent;
            border-top: 7px solid #667eea;
            margin-right: 10px;
        }
        
        QComboBox QAbstractItemView {
            background-color: white;
            border: 2px solid #667eea;
            border-radius: 8px;
            selection-background-color: #667eea;
            selection-color: white;
            padding: 5px;
        }
        
        QLineEdit {
            background-color: white;
            border: 2px solid #e0e6ed;
            border-radius: 8px;
            padding: 10px 15px;
            color: #2c3e50;
        }
        
        QLineEdit:hover {
            border: 2px solid #667eea;
        }
        
        QLineEdit:focus {
            border: 2px solid #764ba2;
        }
        
        QSpinBox {
            background-color: white;
            border: 2px solid #e0e6ed;
            border-radius: 8px;
            padding: 10px 15px;
            color: #2c3e50;
        }
        
        QSpinBox:hover {
            border: 2px solid #667eea;
        }
        
        QSpinBox:focus {
            border: 2px solid #764ba2;
        }
        
        QSpinBox::up-button, QSpinBox::down-button {
            background-color: #667eea;
            border: none;
            border-radius: 4px;
            width: 22px;
            margin: 2px;
        }
        
        QSpinBox::up-button:hover, QSpinBox::down-button:hover {
            background-color: #764ba2;
        }
        
        QSpinBox::up-arrow {
            image: none;
            border-left: 5px solid transparent;
            border-right: 5px solid transparent;
            border-bottom: 6px solid white;
        }
        
        QSpinBox::down-arrow {
            image: none;
            border-left: 5px solid transparent;
            border-right: 5px solid transparent;
            border-top: 6px solid white;
        }
        
        QTextEdit {
            background-color: #f8f9fa;
            border: 2px solid #e0e6ed;
            border-radius: 10px;
            padding: 15px;
            color: #2c3e50;
            font-family: 'Itim', 'Consolas', 'Courier New', monospace;
            font-size: 11pt;
            line-height: 1.8;
        }
        
        QMessageBox {
            background-color: white;
        }
        
        QMessageBox QPushButton {
            min-width: 90px;
            padding: 10px 20px;
        }
        
        QScrollBar:vertical {
            background: #f0f0f0;
            width: 12px;
            border-radius: 6px;
        }
        
        QScrollBar::handle:vertical {
            background: #667eea;
            border-radius: 6px;
            min-height: 20px;
        }
        
        QScrollBar::handle:vertical:hover {
            background: #764ba2;
        }
        
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
            height: 0px;
        }
    """


def get_title_frame_style():
    """ส่งคืน style สำหรับ title frame"""
    return """
        QFrame {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #667eea, stop:1 #764ba2);
            border-radius: 15px;
            padding: 25px;
        }
    """


def get_label_style(color='#2c3e50', bold=False, size=11):
    """ส่งคืน style สำหรับ label"""
    weight = 'bold' if bold else 'normal'
    return f"""
        QLabel {{
            color: {color};
            font-weight: {weight};
            font-size: {size}pt;
            background: transparent;
        }}
    """


# Icons (ใช้ข้อความแทน emoji เพื่อรองรับฟอนต์ Itim)
ICONS = {
    'map': '●',
    'search': '●',
    'location': '●',
    'target': '●',
    'ruler': '●',
    'add': '+',
    'reset': '↻',
    'check': '✓',
    'cross': '✗',
    'info': 'i',
    'chart': '●',
    'route': '●',
    'pin': '●',
    'compass': '●',
    'distance': '↔',
    'arrow_right': '→',
    'arrow_down': '↓',
    'checkmark': '✓',
    'bullet': '•',
}


def get_icon(name):
    """ดึง icon ตามชื่อ"""
    return ICONS.get(name, '')
