from collections import deque

def bsf_list(grafo, origem):
    
    cor = {}
    distancia = {}
    pai = {}
    Q = deque()
   
    for u in grafo:
        cor[u] = "Branco"
        distancia[u] = float("inf")
        pai[u] = None
    
    cor[origem] = "Cinza"
    distancia[origem] = 0
    pai[origem] = None
    
   
    Q.append(origem)
    
    while Q:
        u = Q.popleft()
        print(f"\nFila antes de remover: {list(Q)}")
        print(f"\nVisitando:{u}")
        
        for v in grafo[u]:
            if cor[v] == "Branco":
                cor[v] = "Cinza"
                print(f"Descobri {v} -> Cinza")
                
                distancia[v] = distancia[u] + 1
                print(f"Distância de {v}: {distancia[v]}")
                
                pai[v] = u
                print(f"Pai de {v}: {pai[v]}")
                
                Q.append(v)
                print(f"Fila: {list(Q)}")
               
                
        cor[u] = "Preto"
        print(f"Finalizando: {u} -> Preto")
               
if __name__ == "__main__":
    grafo = {
        0: [1, 2, 3, 4],
        1: [0, 4, 6],
        2: [5, 6, 7],
        3: [0, 4, 5],
        4: [1, 3],
        5: [2, 3],
        6: [1, 2, 8],
        7: [2, 8],
        8: [6, 8]
    }
    
    bsf_list(grafo, 1)
    
    