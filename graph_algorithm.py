"""
โมดูลสำหรับจัดการ Graph และ Dijkstra's Algorithm
"""
import heapq


class Graph:
    """คลาสสำหรับจัดการ Graph และเส้นทาง"""
    
    def __init__(self):
        self.graph = {}
    
    def add_edge(self, from_node, to_node, weight):
        """เพิ่มเส้นทางระหว่างโหนด (แบบสองทาง)"""
        if from_node not in self.graph:
            self.graph[from_node] = []
        if to_node not in self.graph:
            self.graph[to_node] = []
        
        self.graph[from_node].append((to_node, weight))
        self.graph[to_node].append((from_node, weight))
    
    def dijkstra(self, start, end):
        """
        หาเส้นทางที่สั้นที่สุดด้วย Dijkstra's Algorithm
        ใช้ Priority Queue (heapq) ในการจัดการโหนด
        
        Returns:
            tuple: (path, distance, steps) หรือ (None, None, steps) ถ้าไม่พบเส้นทาง
        """
        # ตรวจสอบว่าโหนดมีอยู่ใน graph
        if start not in self.graph or end not in self.graph:
            return None, None, []
        
        # เก็บระยะทางที่สั้นที่สุดไปยังแต่ละโหนด
        distances = {node: float('inf') for node in self.graph}
        distances[start] = 0
        
        # เก็บเส้นทางที่ผ่านมา
        previous = {node: None for node in self.graph}
        
        # Priority Queue: (ระยะทาง, โหนด)
        pq = [(0, start)]
        visited = set()
        steps = []  # เก็บขั้นตอนการทำงาน
        
        while pq:
            current_distance, current_node = heapq.heappop(pq)
            
            # ถ้าเคยเยี่ยมชมแล้ว ข้าม
            if current_node in visited:
                continue
            
            visited.add(current_node)
            steps.append(f"✓ เยี่ยมชม: {current_node} (ระยะทาง: {current_distance} กม.)")
            
            # ถ้าถึงจุดหมายแล้ว
            if current_node == end:
                break
            
            # ตรวจสอบโหนดข้างเคียง
            for neighbor, weight in self.graph[current_node]:
                distance = current_distance + weight
                
                # ถ้าพบเส้นทางที่สั้นกว่า
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous[neighbor] = current_node
                    heapq.heappush(pq, (distance, neighbor))
                    steps.append(f"  ↳ อัปเดต {neighbor}: {distance} กม. (ผ่าน {current_node})")
        
        # สร้างเส้นทาง
        path = []
        current = end
        while current is not None:
            path.append(current)
            current = previous[current]
        path.reverse()
        
        # ถ้าไม่มีเส้นทาง
        if path[0] != start:
            return None, None, steps
        
        return path, distances[end], steps
    
    def get_nodes(self):
        """ดึงรายชื่อโหนดทั้งหมด"""
        return sorted(list(self.graph.keys()))
    
    def remove_edge(self, from_node, to_node):
        """ลบเส้นทางระหว่างโหนด"""
        if from_node in self.graph:
            self.graph[from_node] = [(n, w) for n, w in self.graph[from_node] if n != to_node]
        if to_node in self.graph:
            self.graph[to_node] = [(n, w) for n, w in self.graph[to_node] if n != from_node]
    
    def get_all_edges(self):
        """ดึงรายการเส้นทางทั้งหมด"""
        edges = []
        seen = set()
        for node in self.graph:
            for neighbor, weight in self.graph[node]:
                edge = tuple(sorted([node, neighbor]))
                if edge not in seen:
                    seen.add(edge)
                    edges.append((node, neighbor, weight))
        return edges
