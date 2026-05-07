# ЗАДАНИЕ №2
import numpy as np

# Исходные данные
edges = [(4, 0), (0, 1), (1, 4), (1, 2), (3, 1), (4, 3), (4, 2), (2, 3)]
N = 5  # Вершины
M = 8  # Дуги

# Матрица смежности
adj_matrix = np.zeros((N, N), dtype=int)

for i in range(M):
    u = edges[i][0]  # Откуда выходит дуга
    v = edges[i][1]  # Куда входит
    adj_matrix[u][v] = 1

# Матрица инцидентности
inc_matrix = np.zeros((N, M), dtype=int)

for i in range(M):
    u = edges[i][0]  # Начало дуги
    v = edges[i][1]  # Конец дуги
    inc_matrix[u][i] = 1
    inc_matrix[v][i] = -1

# Список смежности
adj_dict = {}
for i in range(N):
    adj_dict[i] = [] # Создание пустого списка для каждой вершины

for i in range(M):
    u = edges[i][0]
    v = edges[i][1]
    adj_dict[u].append(v)

# Списки дуг
edge_list = np.array(edges)

# Упорядоченный список
ordered_list = sorted(edges)
ordered_list = np.array(ordered_list)

# ВЫВОД
print("Матрица смежности:")
print(adj_matrix)

print("Матрица инцидентности:")
print(inc_matrix)

print("Список смежности:")
for key in adj_dict:
    print(key, ":", adj_dict[key])

print("Список дуг:")
print(edge_list)

print("Упорядоченный список дуг:")
print(ordered_list)

# ЗАДАНИЕ №3
# Функция для просмотра исходящих дуг
def get_outgoing_edges(graph, rep_type, v):
    res = []

    if rep_type == "матрица смежности":
        for j in range(len(graph)):
            if graph[v][j] == 1:
                res.append((v, j))

    elif rep_type == "матрица инцидентности":
        num_vertices = graph.shape[0]
        num_edges = graph.shape[1]
        for e in range(num_edges):
            if graph[v][e] == 1:
                for i in range(num_vertices):
                    if graph[i][e] == -1:
                        res.append((v, i))

    elif rep_type == "список смежности":
        for neighbor in graph[v]:
            res.append((v, neighbor))

    elif rep_type == "список дуг" or rep_type == "упорядоченный список дуг":
        for edge in graph:
            if edge[0] == v:
                res.append((int(edge[0]), int(edge[1])))

    return res

print("Исходящие из вершины 4 (матрица смежности):")
print(get_outgoing_edges(adj_matrix, "матрица смежности", 4))

print("Исходящие из вершины 1 (матрица инцидентности):")
print(get_outgoing_edges(inc_matrix, "матрица инцидентности", 1))

print("Исходящие из вершины 4 (список смежности):")
print(get_outgoing_edges(adj_dict, "список смежности", 4))

print("Исходящие из вершины 3 (упорядоченный список дуг):")
print(get_outgoing_edges(ordered_list, "упорядоченный список дуг", 3))

# ЗАДАНИЕ №4
# Функция для перевода графа из одного представления в другое
def convert_graph(graph, from_rep, to_rep):
    edges_found = []
    n = 0

    # Шаг 1: Читаем исходный формат и определяем n
    if from_rep == "матрица смежности":
        n = len(graph)
        for i in range(n):
            for j in range(n):
                if graph[i][j] == 1:
                    edges_found.append((i, j))

    elif from_rep == "матрица инцидентности":
        n = graph.shape[0]
        m = graph.shape[1]
        for e in range(m):
            u, v = -1, -1
            for i in range(n):
                if graph[i][e] == 1: u = i
                if graph[i][e] == -1: v = i
            edges_found.append((u, v))

    elif from_rep == "список смежности":
        n = len(graph)
        for u in graph:
            for v in graph[u]:
                edges_found.append((u, v))

    elif from_rep == "список дуг":
        if len(graph) > 0:
            n = int(np.max(graph)) + 1
        for edge in graph:
            edges_found.append((int(edge[0]), int(edge[1])))

    # Шаг 2: Создаем из списка дуг требуемое представление
    if to_rep == "матрица смежности":
        new_res = np.zeros((n, n), dtype=int)
        for u, v in edges_found:
            new_res[u][v] = 1
        return new_res

    elif to_rep == "матрица инцидентности":
        m_new = len(edges_found)
        new_res = np.zeros((n, m_new), dtype=int)
        for i in range(m_new):
            u, v = edges_found[i]
            new_res[u][i] = 1
            new_res[v][i] = -1
        return new_res

    elif to_rep == "список смежности":
        new_res = {i: [] for i in range(n)}
        for u, v in edges_found:
            new_res[u].append(v)
        return new_res

    elif to_rep == "список дуг":
        return np.array(edges_found)


# Тест Задания 4
print("\nТест перевода (из списка смежности в матрицу смежности):")
new_matrix = convert_graph(adj_dict, "список смежности", "матрица смежности")
print(new_matrix)

print("\nТест перевода (из списка дуг в список смежности):")
new_dict = convert_graph(edge_list, "список дуг", "список смежности")
print(new_dict)