from collections import deque

def bfs (grafo, origem):
    fila = deque()      
    
    visitados = set() 
    
    fila.append(origem)
          
    visitados.add(origem)
    
    while fila:
       vertice = fila.popleft()
       
       print(vertice)
       
       for vizinho in grafo[vertice]:
           vertice = 1
           
           if vizinho not in visitados:
               visitados.add(vizinho)
               fila.append(vizinho)
               
               

if __name__ == "__main__":
    # Dicionario representado uma lista de adjacencia
    grafo = { 
        1: [2, 3, 4, 5],
        2: [1, 4],
        3: [1, 5, 6],
        4: [1, 2],
        5: [1, 3, 6],
        6: [3, 5]
    }
    

    bfs(grafo, 1)
