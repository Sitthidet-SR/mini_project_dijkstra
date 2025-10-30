"""
โมดูลสำหรับเนื้อหา HTML ของแท็บต่างๆ
"""


def get_user_guide_html():
    """สร้าง HTML สำหรับคู่มือการใช้งาน"""
    return """
    <html>
    <head>
        <style>
            body { font-family: 'Itim', 'Segoe UI', Arial, sans-serif; line-height: 1.8; color: #2c3e50; }
            h2 { color: #667eea; border-bottom: 3px solid #764ba2; padding-bottom: 10px; }
            h3 { color: #764ba2; margin-top: 20px; }
            .step { background: #f8f9fa; padding: 15px; margin: 10px 0; border-radius: 8px; border-left: 4px solid #667eea; }
            .feature { background: #e8f4f8; padding: 12px; margin: 8px 0; border-radius: 6px; }
            .icon { font-size: 18px; }
            ul { padding-left: 25px; }
            li { margin: 8px 0; }
            code { background: #f0f0f0; padding: 2px 6px; border-radius: 4px; color: #e74c3c; }
        </style>
    </head>
    <body>
        <h2>📖 คู่มือการใช้งานโปรแกรม</h2>
        
        <h3>🎯 วัตถุประสงค์</h3>
        <p>โปรแกรมนี้ช่วยคำนวณเส้นทางที่สั้นที่สุดระหว่างสองจุด โดยใช้อัลกอริทึม Dijkstra 
        เหมาะสำหรับการวางแผนเส้นทาง การขนส่ง และการศึกษาโครงสร้างข้อมูล Graph</p>
        
        <h3>🔍 การคำนวณเส้นทาง</h3>
        <div class="step">
            <strong>ขั้นตอนที่ 1:</strong> เลือกจุดเริ่มต้นจาก dropdown <code>📍 จาก</code><br>
            <strong>ขั้นตอนที่ 2:</strong> เลือกจุดหมายจาก dropdown <code>🎯 ไป</code><br>
            <strong>ขั้นตอนที่ 3:</strong> กดปุ่ม <code>🔍 คำนวณเส้นทาง</code><br>
            <strong>ผลลัพธ์:</strong> ระบบจะแสดงเส้นทางที่สั้นที่สุด ระยะทางรวม และขั้นตอนการทำงาน
        </div>
        
        <h3>➕ การเพิ่มเส้นทางใหม่</h3>
        <div class="step">
            <strong>ขั้นตอนที่ 1:</strong> กรอกชื่อเมือง/โหนดต้นทางในช่อง <code>📌 จาก</code><br>
            <strong>ขั้นตอนที่ 2:</strong> กรอกชื่อเมือง/โหนดปลายทางในช่อง <code>🎯 ไป</code><br>
            <strong>ขั้นตอนที่ 3:</strong> ระบุระยะทางเป็นกิโลเมตร<br>
            <strong>ขั้นตอนที่ 4:</strong> กดปุ่ม <code>➕ เพิ่มเส้นทาง</code><br>
            <strong>หมายเหตุ:</strong> เส้นทางจะเป็นแบบสองทาง (Undirected Graph)
        </div>
        
        <h3>🔄 การรีเซ็ตข้อมูล</h3>
        <div class="step">
            กดปุ่ม <code>🔄 รีเซ็ต</code> เพื่อลบเส้นทางที่เพิ่มเข้ามาทั้งหมด 
            และคืนค่ากลับไปเป็นข้อมูลเริ่มต้น (เส้นทางระหว่างเมืองในประเทศไทย)
        </div>
        
        <h3>✨ ฟีเจอร์พิเศษ</h3>
        <div class="feature">
            <strong>📊 แสดงขั้นตอนการทำงาน:</strong> ดูได้ว่าอัลกอริทึมเยี่ยมชมโหนดในลำดับใด
        </div>
        <div class="feature">
            <strong>🗺️ แสดงเส้นทางทั้งหมด:</strong> ดูโครงสร้าง Graph ที่มีในระบบ
        </div>
        <div class="feature">
            <strong>🎨 UI ที่สวยงาม:</strong> ออกแบบด้วย Modern Design และใช้งานง่าย
        </div>
        
        <h3>💡 เคล็ดลับ</h3>
        <ul>
            <li>สามารถเพิ่มเมือง/โหนดใหม่ได้ไม่จำกัด</li>
            <li>ชื่อเมือง/โหนดสามารถเป็นภาษาไทยหรือภาษาอังกฤษก็ได้</li>
            <li>ระยะทางสามารถตั้งค่าได้ตั้งแต่ 1-9999 กิโลเมตร</li>
            <li>ถ้าไม่มีเส้นทางเชื่อมต่อกัน ระบบจะแจ้งเตือน</li>
        </ul>
    </body>
    </html>
    """


def get_algorithm_explanation_html():
    """สร้าง HTML สำหรับอธิบายอัลกอริทึม"""
    return """
    <html>
    <head>
        <style>
            body { font-family: 'Itim', 'Segoe UI', Arial, sans-serif; line-height: 1.8; color: #2c3e50; }
            h2 { color: #667eea; border-bottom: 3px solid #764ba2; padding-bottom: 10px; }
            h3 { color: #764ba2; margin-top: 20px; }
            .concept { background: #f8f9fa; padding: 15px; margin: 10px 0; border-radius: 8px; border-left: 4px solid #4facfe; }
            .step-box { background: #fff3cd; padding: 12px; margin: 8px 0; border-radius: 6px; border-left: 4px solid #ffc107; }
            .complexity { background: #d4edda; padding: 12px; margin: 10px 0; border-radius: 6px; border-left: 4px solid #28a745; }
            .example { background: #f0e6ff; padding: 15px; margin: 10px 0; border-radius: 8px; }
            code { background: #f0f0f0; padding: 2px 6px; border-radius: 4px; font-family: 'Consolas', monospace; color: #e74c3c; }
            ul, ol { padding-left: 25px; }
            li { margin: 8px 0; }
        </style>
    </head>
    <body>
        <h2>🧭 Dijkstra's Algorithm</h2>
        
        <h3>📚 ความเป็นมา</h3>
        <div class="concept">
            <strong>Dijkstra's Algorithm</strong> คิดค้นโดย <strong>Edsger W. Dijkstra</strong> 
            นักวิทยาศาสตร์คอมพิวเตอร์ชาวดัตช์ ในปี <strong>1956</strong><br><br>
            เป็นอัลกอริทึมสำหรับหาเส้นทางที่สั้นที่สุด (Shortest Path) จากจุดเริ่มต้นไปยังจุดหมายปลายทาง
            ในกราฟที่มีน้ำหนัก (Weighted Graph) โดยน้ำหนักต้องเป็นค่าบวก
        </div>
        
        <h3>🎯 หลักการทำงาน</h3>
        <div class="concept">
            อัลกอริทึมใช้หลักการ <strong>Greedy Algorithm</strong> โดยเลือกโหนดที่มีระยะทางสั้นที่สุด
            จากจุดเริ่มต้นในแต่ละรอบ และอัปเดตระยะทางของโหนดข้างเคียง
        </div>
        
        <h3>📋 ขั้นตอนการทำงาน</h3>
        <ol>
            <li class="step-box">
                <strong>เริ่มต้น (Initialization)</strong><br>
                • ตั้งระยะทางของจุดเริ่มต้นเป็น 0<br>
                • ตั้งระยะทางของโหนดอื่นๆ เป็น ∞ (infinity)<br>
                • สร้าง Priority Queue และใส่จุดเริ่มต้น
            </li>
            
            <li class="step-box">
                <strong>เลือกโหนด (Selection)</strong><br>
                • เลือกโหนดที่มีระยะทางสั้นที่สุดจาก Priority Queue<br>
                • ทำเครื่องหมายว่าเยี่ยมชมแล้ว (Visited)
            </li>
            
            <li class="step-box">
                <strong>อัปเดตระยะทาง (Relaxation)</strong><br>
                • ตรวจสอบโหนดข้างเคียงทั้งหมด<br>
                • ถ้าพบเส้นทางที่สั้นกว่า ให้อัปเดตระยะทาง<br>
                • เพิ่มโหนดที่อัปเดตเข้า Priority Queue
            </li>
            
            <li class="step-box">
                <strong>ทำซ้ำ (Iteration)</strong><br>
                • ทำซ้ำขั้นตอนที่ 2-3 จนกว่าจะถึงจุดหมาย<br>
                • หรือจนกว่า Priority Queue จะว่าง
            </li>
            
            <li class="step-box">
                <strong>สร้างเส้นทาง (Path Construction)</strong><br>
                • ย้อนกลับจากจุดหมายไปยังจุดเริ่มต้น<br>
                • ใช้ข้อมูล Previous Node ที่เก็บไว้
            </li>
        </ol>
        
        <h3>⚡ ความซับซ้อน (Complexity)</h3>
        <div class="complexity">
            <strong>Time Complexity:</strong> <code>O((V + E) log V)</code><br>
            • V = จำนวนโหนด (Vertices)<br>
            • E = จำนวนเส้นทาง (Edges)<br>
            • ใช้ Priority Queue (Binary Heap)<br><br>
            
            <strong>Space Complexity:</strong> <code>O(V)</code><br>
            • เก็บระยะทาง, Previous Node, และ Visited Set
        </div>
        
        <h3>🔧 โครงสร้างข้อมูลที่ใช้</h3>
        <div class="concept">
            <strong>1. Graph (Adjacency List)</strong><br>
            • เก็บโหนดและเส้นทางที่เชื่อมต่อ<br>
            • ประสิทธิภาพดีสำหรับ Sparse Graph<br><br>
            
            <strong>2. Priority Queue (Min Heap)</strong><br>
            • จัดการลำดับโหนดตามระยะทาง<br>
            • ใช้ <code>heapq</code> module ของ Python<br>
            • Push/Pop ใช้เวลา O(log n)<br><br>
            
            <strong>3. Dictionary</strong><br>
            • เก็บระยะทาง (distances)<br>
            • เก็บโหนดก่อนหน้า (previous)<br><br>
            
            <strong>4. Set</strong><br>
            • เก็บโหนดที่เยี่ยมชมแล้ว (visited)<br>
            • ตรวจสอบได้เร็ว O(1)
        </div>
        
        <h3>✅ ข้อดี</h3>
        <ul>
            <li>หาเส้นทางที่สั้นที่สุดได้อย่างแม่นยำ</li>
            <li>ประสิทธิภาพดี เหมาะกับกราฟขนาดใหญ่</li>
            <li>ใช้งานง่าย เข้าใจได้ไม่ยาก</li>
            <li>รองรับกราฟที่มีน้ำหนักต่างกัน</li>
        </ul>
        
        <h3>⚠️ ข้อจำกัด</h3>
        <ul>
            <li>ใช้ได้เฉพาะกราฟที่มีน้ำหนักเป็นค่าบวก</li>
            <li>ถ้ามีน้ำหนักติดลบ ต้องใช้ Bellman-Ford Algorithm</li>
            <li>คำนวณเส้นทางจากจุดเดียวไปยังทุกจุด (Single Source)</li>
        </ul>
        
        <h3>🌟 การประยุกต์ใช้</h3>
        <div class="example">
            <strong>1. ระบบนำทาง GPS</strong> - หาเส้นทางที่เร็วที่สุด<br>
            <strong>2. เครือข่ายคอมพิวเตอร์</strong> - Routing Protocol (OSPF)<br>
            <strong>3. การขนส่งและโลจิสติกส์</strong> - วางแผนเส้นทางส่งสินค้า<br>
            <strong>4. เกม</strong> - AI Pathfinding<br>
            <strong>5. โครงข่ายสังคม</strong> - หาความสัมพันธ์ที่ใกล้ที่สุด
        </div>
    </body>
    </html>
    """


def get_about_html():
    """สร้าง HTML สำหรับข้อมูลผู้สร้าง"""
    return """
    <html>
    <head>
        <style>
            body { 
                font-family: 'Itim', 'Segoe UI', Arial, sans-serif; 
                line-height: 1.8; 
                color: #2c3e50;
                padding: 20px;
                background: #f5f7fa;
            }
            h2 {
                color: #667eea;
                font-size: 20pt;
                margin-top: 25px;
                margin-bottom: 15px;
                border-bottom: 3px solid #667eea;
                padding-bottom: 10px;
            }
            h3 {
                color: #764ba2;
                font-size: 16pt;
                margin-top: 20px;
            }
            .banner {
                text-align: center;
                background: white;
                border: 4px solid #667eea;
                padding: 50px 30px;
                border-radius: 20px;
                margin-bottom: 30px;
            }
            .banner-title {
                margin: 0;
                font-size: 48pt;
                color: #667eea;
                font-weight: bold;
                line-height: 1.2;
            }
            .banner-subtitle {
                margin: 15px 0 0 0;
                font-size: 18pt;
                color: #764ba2;
                font-weight: 500;
            }
            .card {
                background: white;
                padding: 25px;
                margin: 20px 0;
                border-radius: 12px;
                border: 2px solid #e0e6ed;
                box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            }
            .info-row {
                padding: 12px;
                margin: 8px 0;
                background: #f8f9fa;
                border-radius: 8px;
                border-left: 4px solid #667eea;
            }
            .info-label {
                font-weight: bold;
                color: #667eea;
                font-size: 12pt;
                display: inline-block;
                min-width: 150px;
            }
            .info-value {
                color: #2c3e50;
                font-size: 12pt;
            }
            .tech-container {
                display: flex;
                flex-wrap: wrap;
                gap: 12px;
                margin: 15px 0;
            }
            .tech-badge {
                background: #667eea;
                color: white;
                padding: 10px 18px;
                border-radius: 25px;
                font-weight: bold;
                font-size: 11pt;
                border: 2px solid #667eea;
            }
            .feature-item {
                padding: 15px;
                margin: 10px 0;
                background: #e8f4f8;
                border-radius: 10px;
                border-left: 5px solid #4facfe;
                color: #2c3e50;
                font-size: 12pt;
            }
            .feature-icon {
                color: #4facfe;
                font-weight: bold;
                margin-right: 10px;
                font-size: 16pt;
            }
            .contact-box {
                background: white;
                border: 3px solid #667eea;
                padding: 30px;
                border-radius: 12px;
                text-align: center;
                margin-top: 20px;
            }
            .contact-title {
                color: #667eea;
                font-size: 22pt;
                margin-top: 0;
                margin-bottom: 15px;
                font-weight: bold;
            }
            .contact-text {
                color: #2c3e50;
                font-size: 13pt;
                line-height: 2;
            }
            .contact-item {
                background: #f8f9fa;
                padding: 12px;
                margin: 10px 0;
                border-radius: 8px;
                border-left: 4px solid #667eea;
                color: #2c3e50;
                font-size: 12pt;
            }
            .footer-box {
                text-align: center;
                background: white;
                padding: 20px;
                margin-top: 30px;
                border-radius: 10px;
                border: 2px solid #e0e6ed;
            }
            .footer-text {
                color: #2c3e50;
                font-size: 11pt;
                line-height: 1.8;
            }
            ul {
                padding-left: 25px;
            }
            li {
                margin: 10px 0;
                color: #2c3e50;
                font-size: 12pt;
            }
        </style>
    </head>
    <body>
        <div class="banner">
            <div class="banner-title">โปรแกรมคำนวณเส้นทาง</div>
            <div class="banner-subtitle">Route Optimization with Dijkstra's Algorithm</div>
        </div>
        
        <div class="card">
            <h2>📋 ข้อมูลโปรเจค</h2>
            
            <div class="info-row">
                <span class="info-label">ชื่อโปรเจค:</span>
                <span class="info-value">โปรแกรมคำนวณเส้นทางที่สั้นที่สุด</span>
            </div>
            
            <div class="info-row">
                <span class="info-label">เวอร์ชัน:</span>
                <span class="info-value">1.0.0</span>
            </div>
            
            <div class="info-row">
                <span class="info-label">ภาษา:</span>
                <span class="info-value">Python 3.x</span>
            </div>
            
            <div class="info-row">
                <span class="info-label">GUI Framework:</span>
                <span class="info-value">PyQt6</span>
            </div>
            
            <div class="info-row">
                <span class="info-label">อัลกอริทึม:</span>
                <span class="info-value">Dijkstra's Algorithm</span>
            </div>
            
            <div class="info-row">
                <span class="info-label">ปีที่สร้าง:</span>
                <span class="info-value">2025</span>
            </div>
        </div>
        
        <div class="card">
            <h2>🛠️ เทคโนโลยีที่ใช้</h2>
            <div class="tech-container">
                <div class="tech-badge">🐍 Python</div>
                <div class="tech-badge">🎨 PyQt6</div>
                <div class="tech-badge">📊 Graph Theory</div>
                <div class="tech-badge">🧮 Dijkstra's Algorithm</div>
                <div class="tech-badge">📦 heapq</div>
                <div class="tech-badge">💾 Data Structures</div>
            </div>
        </div>
        
        <div class="card">
            <h2>✨ คุณสมบัติหลัก</h2>
            
            <div class="feature-item">
                <span class="feature-icon">✓</span>
                คำนวณเส้นทางที่สั้นที่สุดด้วย Dijkstra's Algorithm
            </div>
            
            <div class="feature-item">
                <span class="feature-icon">✓</span>
                แสดงขั้นตอนการทำงานของอัลกอริทึมแบบละเอียด
            </div>
            
            <div class="feature-item">
                <span class="feature-icon">✓</span>
                เพิ่มและจัดการเส้นทางได้แบบ Real-time
            </div>
            
            <div class="feature-item">
                <span class="feature-icon">✓</span>
                UI ที่สวยงามและใช้งานง่าย
            </div>
            
            <div class="feature-item">
                <span class="feature-icon">✓</span>
                รองรับการแสดงผลแบบ Responsive
            </div>
            
            <div class="feature-item">
                <span class="feature-icon">✓</span>
                มีคู่มือการใช้งานและอธิบายอัลกอริทึมครบถ้วน
            </div>
        </div>
        
        <div class="card">
            <h2>📚 โครงสร้างโปรเจค</h2>
            
            <div class="info-row">
                <span class="info-label">main.py</span>
                <span class="info-value">ไฟล์หลัก - จัดการ logic และ event handling</span>
            </div>
            
            <div class="info-row">
                <span class="info-label">ui_components.py</span>
                <span class="info-value">UI Components - Banner, Cards, Widgets</span>
            </div>
            
            <div class="info-row">
                <span class="info-label">ui_content.py</span>
                <span class="info-value">HTML Content - คู่มือและเนื้อหาต่างๆ</span>
            </div>
            
            <div class="info-row">
                <span class="info-label">graph_algorithm.py</span>
                <span class="info-value">Graph และ Dijkstra's Algorithm</span>
            </div>
            
            <div class="info-row">
                <span class="info-label">ui_styles.py</span>
                <span class="info-value">Stylesheets และ Icons</span>
            </div>
        </div>
        
        <div class="card">
            <h2>🎓 วัตถุประสงค์</h2>
            <p style="color: #2c3e50; font-size: 12pt;">โปรเจคนี้สร้างขึ้นเพื่อ:</p>
            <ul>
                <li>ศึกษาและทำความเข้าใจ Dijkstra's Algorithm</li>
                <li>ประยุกต์ใช้โครงสร้างข้อมูล Graph และ Priority Queue</li>
                <li>พัฒนาทักษะการสร้าง GUI ด้วย PyQt6</li>
                <li>ฝึกการออกแบบ UI/UX ที่ทันสมัย</li>
                <li>เรียนรู้การจัดการโค้ดแบบ Modular</li>
            </ul>
        </div>
        
        <div class="contact-box">
            <div class="contact-title">ติดต่อ</div>
            <div class="contact-text">
                หากมีคำถามหรือข้อเสนอแนะ สามารถติดต่อได้ที่:
            </div>
            
            <div class="contact-item">
                <strong>📧 Email:</strong> Sitthidet.SR@gmail.com
            </div>
            
            <div class="contact-item">
                <strong>🌐 GitHub:</strong> github.com/Sitthidet-SR
            </div>
            
        </div>
        
        <div class="footer-box">
            <div class="footer-text">
                <strong style="font-size: 13pt;">โปรแกรมคำนวณเส้นทาง v1.0.0</strong><br>
                สร้างด้วย ❤️ โดยใช้ Python และ PyQt6<br>
                © 2025 All Rights Reserved
            </div>
        </div>
    </body>
    </html>
    """
