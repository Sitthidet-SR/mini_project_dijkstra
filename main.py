"""
โปรแกรมคำนวณเส้นทาง (Route Optimization)
ใช้ Dijkstra's Algorithm ในการหาเส้นทางที่สั้นที่สุด
"""
import sys
import os
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, 
    QTextEdit, QMessageBox, QTabWidget, QScrollArea
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFontDatabase

from graph_algorithm import Graph
from ui_styles import get_main_stylesheet, get_icon
from ui_components import BannerWidget, RouteCalculatorCard, AddRouteCard
from ui_content import get_user_guide_html, get_algorithm_explanation_html, get_about_html


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("โปรแกรมคำนวณเส้นทาง - Dijkstra's Algorithm")
        self.setGeometry(100, 100, 1000, 700)
        self.setMinimumSize(900, 600)
        
        # สร้าง Graph ตัวอย่าง
        self.graph = Graph()
        self.setup_sample_graph()
        
        # ตั้งค่า stylesheet
        self.setStyleSheet(get_main_stylesheet())
        
        # สร้าง UI
        self.setup_ui()
    
    def setup_sample_graph(self):
        routes = [
            ("กรุงเทพฯ", "นครปฐม", 56),
            ("กรุงเทพฯ", "ชลบุรี", 80),
            ("กรุงเทพฯ", "อยุธยา", 76),
            ("นครปฐม", "ราชบุรี", 80),
            ("ราชบุรี", "เพชรบุรี", 90),
            ("เพชรบุรี", "หัวหิน", 60),
            ("ชลบุรี", "ระยอง", 70),
            ("ระยอง", "จันทบุรี", 80),
            ("อยุธยา", "ลพบุรี", 68),
            ("ลพบุรี", "นครสวรรค์", 120),
            ("นครสวรรค์", "พิษณุโลก", 110),
            ("พิษณุโลก", "เชียงใหม่", 380),
        ]
        
        for from_city, to_city, distance in routes:
            self.graph.add_edge(from_city, to_city, distance)
    
    def setup_ui(self):
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")
        self.setCentralWidget(scroll)
        
        container = QWidget()
        scroll.setWidget(container)
        
        main_layout = QVBoxLayout()
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(12, 12, 12, 12)
        container.setLayout(main_layout)
        
        self.banner = BannerWidget(self.graph)
        main_layout.addWidget(self.banner)
        
        self.route_card = RouteCalculatorCard(self.graph, self.calculate_route)
        main_layout.addWidget(self.route_card)
        
        self.add_card = AddRouteCard(self.add_new_route, self.reset_graph)
        main_layout.addWidget(self.add_card)
        

        self.tab_widget = QTabWidget()
        self.tab_widget.setStyleSheet("""
            QTabWidget::pane {
                border: 2px solid #e0e6ed;
                border-radius: 10px;
                background: white;
                padding: 10px;
            }
            QTabBar::tab {
                background: #f5f7fa;
                color: #2c3e50;
                padding: 12px 24px;
                margin-right: 4px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                font-weight: bold;
                font-size: 11pt;
            }
            QTabBar::tab:selected {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #667eea, stop:1 #764ba2);
                color: white;
            }
            QTabBar::tab:hover:!selected {
                background: #e0e6ed;
            }
        """)
        
        result_tab = QWidget()
        result_layout = QVBoxLayout()
        result_tab.setLayout(result_layout)
        self.result_text = QTextEdit()
        self.result_text.setReadOnly(True)
        self.result_text.setMinimumHeight(250)
        result_layout.addWidget(self.result_text)
        self.tab_widget.addTab(result_tab, "ผลลัพธ์")
        
        guide_tab = QWidget()
        guide_layout = QVBoxLayout()
        guide_tab.setLayout(guide_layout)
        self.guide_text = QTextEdit()
        self.guide_text.setReadOnly(True)
        self.guide_text.setHtml(get_user_guide_html())
        guide_layout.addWidget(self.guide_text)
        self.tab_widget.addTab(guide_tab, "คู่มือการใช้งาน")
        
        algo_tab = QWidget()
        algo_layout = QVBoxLayout()
        algo_tab.setLayout(algo_layout)
        self.algo_text = QTextEdit()
        self.algo_text.setReadOnly(True)
        self.algo_text.setHtml(get_algorithm_explanation_html())
        algo_layout.addWidget(self.algo_text)
        self.tab_widget.addTab(algo_tab, "Dijkstra's Algorithm")
        
        about_tab = QWidget()
        about_layout = QVBoxLayout()
        about_tab.setLayout(about_layout)
        self.about_text = QTextEdit()
        self.about_text.setReadOnly(True)
        self.about_text.setHtml(get_about_html())
        about_layout.addWidget(self.about_text)
        self.tab_widget.addTab(about_tab, "ผู้สร้าง")
        
        main_layout.addWidget(self.tab_widget, 1)
        self.display_graph_info()
    
    def display_graph_info(self):
        info = "╔═══════════════════════════════════════════════════════════════════╗\n"
        info += "║                    เส้นทางที่มีในระบบ                                   ║\n"
        info += "╚═══════════════════════════════════════════════════════════════════╝\n\n"
        
        for i, node in enumerate(sorted(self.graph.graph.keys()), 1):
            info += f"[{i}] {node}\n"
            for neighbor, weight in sorted(self.graph.graph[node]):
                info += f"    ├─→ {neighbor} ({weight} กม.)\n"
            info += "\n"
        
        info += f"สรุป: {len(self.graph.get_nodes())} โหนด, {len(self.graph.get_all_edges())} เส้นทาง"
        
        self.result_text.setText(info)
        self.banner.update_stats()
    
    def calculate_route(self):
        start = self.route_card.start_combo.currentText()
        end = self.route_card.end_combo.currentText()
        
        if start == end:
            result = "╔═══════════════════════════════════════════════════════════════════╗\n"
            result += "║                         ข้อผิดพลาด                               ║\n"
            result += "╚═══════════════════════════════════════════════════════════════════╝\n\n"
            result += "✗ จุดเริ่มต้นและจุดหมายต้องไม่เหมือนกัน!\n"
            self.result_text.setText(result)
            return
        
        path, distance, steps = self.graph.dijkstra(start, end)
        
        result = "╔═══════════════════════════════════════════════════════════════════╗\n"
        result += f"║  การคำนวณเส้นทาง: {start} → {end}".ljust(69) + "║\n"
        result += "╚═══════════════════════════════════════════════════════════════════╝\n\n"
        
        if path is None:
            result += "✗ ไม่พบเส้นทางที่เชื่อมต่อกัน\n"
        else:
            result += "┌─ เส้นทางที่สั้นที่สุด\n"
            result += "│\n"
            
            for i, node in enumerate(path):
                if i == 0:
                    result += f"│  [เริ่มต้น] {node}\n"
                elif i == len(path) - 1:
                    result += f"│       ↓\n"
                    result += f"│  [จุดหมาย] {node}\n"
                else:
                    result += f"│       ↓\n"
                    result += f"│      {node}\n"
            
            result += "│\n"
            result += f"└─ ระยะทางรวม: {distance} กิโลเมตร\n\n"
            
            result += "┌─ ขั้นตอนการทำงานของ Dijkstra's Algorithm\n"
            result += "│\n"
            for step in steps:
                result += f"│  {step}\n"
            result += "│\n"
            result += "└─ เสร็จสิ้นการคำนวณ\n"
        
        self.result_text.setText(result)
    
    def add_new_route(self):
        from_node = self.add_card.add_from_input.text().strip()
        to_node = self.add_card.add_to_input.text().strip()
        distance = self.add_card.add_distance_input.value()
        
        if not from_node or not to_node:
            QMessageBox.warning(
                self, 
                "ข้อมูลไม่ครบ", 
                "กรุณากรอกชื่อเมือง/โหนดทั้งสองจุด"
            )
            return
        
        if from_node == to_node:
            QMessageBox.warning(
                self, 
                "ข้อมูลไม่ถูกต้อง", 
                "จุดเริ่มต้นและจุดหมายต้องไม่เหมือนกัน"
            )
            return
        
        self.graph.add_edge(from_node, to_node, distance)
        self.route_card.update_nodes()
        self.display_graph_info()
        self.add_card.clear_inputs()
        
        QMessageBox.information(
            self, 
            "สำเร็จ", 
            f"เพิ่มเส้นทาง {from_node} ↔ {to_node} ({distance} กม.) เรียบร้อยแล้ว"
        )
    
    def reset_graph(self):
        reply = QMessageBox.question(
            self,
            "ยืนยันการรีเซ็ต",
            "คุณต้องการรีเซ็ตเส้นทางทั้งหมดกลับไปเป็นค่าเริ่มต้นหรือไม่?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.graph = Graph()
            self.setup_sample_graph()
            self.route_card.update_nodes()
            self.display_graph_info()
            QMessageBox.information(
                self, 
                "สำเร็จ", 
                "รีเซ็ตเส้นทางเรียบร้อยแล้ว"
            )


def load_custom_font():
    font_path = os.path.join(os.path.dirname(__file__), "Itim-Regular.ttf")
    
    if os.path.exists(font_path):
        font_id = QFontDatabase.addApplicationFont(font_path)
        if font_id != -1:
            font_families = QFontDatabase.applicationFontFamilies(font_id)
            if font_families:
                print(f"✓ โหลดฟอนต์สำเร็จ: {font_families[0]}")
                return True
        print("⚠ ไม่สามารถโหลดฟอนต์ได้")
        return False
    else:
        print(f"⚠ ไม่พบไฟล์ฟอนต์: {font_path}")
        return False


def main():
    app = QApplication(sys.argv)
    load_custom_font()
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
