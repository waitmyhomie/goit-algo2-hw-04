from collections import defaultdict, deque

class LogisticsNetwork:
    def __init__(self):
        self.graph = defaultdict(lambda: defaultdict(int))
        self.nodes = set()
        
    def add_edge(self, from_node, to_node, capacity):
        self.graph[from_node][to_node] = capacity
        self.nodes.add(from_node)
        self.nodes.add(to_node)
    
    def bfs(self, source, sink, parent):
        visited = {source}
        queue = deque([source])
        
        while queue:
            u = queue.popleft()
            
            for v in self.graph[u]:
                if v not in visited and self.graph[u][v] > 0:
                    visited.add(v)
                    queue.append(v)
                    parent[v] = u
                    if v == sink:
                        return True
        return False
    
    def edmonds_karp(self, source, sink):
        parent = {}
        max_flow = 0
        flows = defaultdict(lambda: defaultdict(int))
        
        while self.bfs(source, sink, parent):
            path_flow = float('inf')
            s = sink
            
            while s != source:
                path_flow = min(path_flow, self.graph[parent[s]][s])
                s = parent[s]
            
            max_flow += path_flow
            v = sink
            
            while v != source:
                u = parent[v]
                self.graph[u][v] -= path_flow
                self.graph[v][u] += path_flow
                flows[u][v] += path_flow
                v = parent[v]
            
            parent = {}
        
        return max_flow, flows

network = LogisticsNetwork()

edges = [
    ("Термінал 1", "Склад 1", 25),
    ("Термінал 1", "Склад 2", 20),
    ("Термінал 1", "Склад 2", 15),  
    ("Термінал 2", "Склад 3", 15),
    ("Термінал 2", "Склад 4", 30),
    ("Термінал 2", "Склад 2", 10),
    
    # Склад 1 → Магазини
    ("Склад 1", "Магазин 1", 15),
    ("Склад 1", "Магазин 2", 10),
    ("Склад 1", "Магазин 3", 20),
    
    # Склад 2 → Магазини
    ("Склад 2", "Магазин 4", 15),
    ("Склад 2", "Магазин 5", 10),
    ("Склад 2", "Магазин 6", 25),
    
    # Склад 3 → Магазини
    ("Склад 3", "Магазин 7", 20),
    ("Склад 3", "Магазин 8", 15),
    ("Склад 3", "Магазин 9", 10),
    
    # Склад 4 → Магазини
    ("Склад 4", "Магазин 10", 20),
    ("Склад 4", "Магазин 11", 10),
    ("Склад 4", "Магазин 12", 15),
    ("Склад 4", "Магазин 13", 5),
    ("Склад 4", "Магазин 14", 10),
]

for from_node, to_node, capacity in edges:
    network.add_edge(from_node, to_node, capacity)

super_source = "ДЖЕРЕЛО"
super_sink = "СТІК"

network.add_edge(super_source, "Термінал 1", 100)
network.add_edge(super_source, "Термінал 2", 100)

for i in range(1, 15):
    network.add_edge(f"Магазин {i}", super_sink, 100)

max_flow, flows = network.edmonds_karp(super_source, super_sink)

print("=" * 60)
print("РЕЗУЛЬТАТИ ОБЧИСЛЕННЯ МАКСИМАЛЬНОГО ПОТОКУ")
print("=" * 60)
print(f"\nЗагальний максимальний потік: {max_flow} одиниць\n")

print("\n1. ПОТОКИ ВІД ТЕРМІНАЛІВ:")
print("-" * 60)
terminal_flows = {}
for terminal in ["Термінал 1", "Термінал 2"]:
    total = sum(flows[terminal].values())
    terminal_flows[terminal] = total
    print(f"{terminal}: {total} одиниць")

print("\n2. ПОТОКИ ДО МАГАЗИНІВ:")
print("-" * 60)
store_flows = {}
for i in range(1, 15):
    store = f"Магазин {i}"
    total = 0
    for warehouse in ["Склад 1", "Склад 2", "Склад 3", "Склад 4"]:
        total += flows[warehouse][store]
    store_flows[store] = total
    print(f"{store}: {total} одиниць")

print("\n3. ТОП-5 МАГАЗИНІВ ЗА ОБСЯГОМ ТОВАРІВ:")
print("-" * 60)
sorted_stores = sorted(store_flows.items(), key=lambda x: x[1], reverse=True)
for i, (store, flow) in enumerate(sorted_stores[:5], 1):
    percentage = (flow / max_flow * 100) if max_flow > 0 else 0
    print(f"{i}. {store}: {flow} од. ({percentage:.1f}% від загального потоку)")

print("\n4. ВУЗЬКІ МІСЦЯ (пропускна здатність < 15):")
print("-" * 60)
for from_node, to_node, capacity in edges:
    if capacity < 15 and flows[from_node][to_node] > 0:
        utilization = (flows[from_node][to_node] / capacity * 100)
        print(f"{from_node} → {to_node}: пропускна {capacity}, використано {flows[from_node][to_node]} ({utilization:.0f}%)")

print("\n5. ДЕТАЛЬНА ТАБЛИЦЯ ПОТОКІВ:")
print("-" * 60)
print(f"{'Від':<15} {'До':<15} {'Ємність':<10} {'Потік':<10} {'Використання'}")
print("-" * 60)
for from_node, to_node, capacity in edges:
    flow = flows[from_node][to_node]
    if flow > 0:
        usage = f"{flow}/{capacity}"
        utilization = f"{(flow/capacity*100):.0f}%"
        print(f"{from_node:<15} {to_node:<15} {capacity:<10} {flow:<10} {utilization}")