from collections import deque

def bsf_matriz(matriz, origem):
    
    cor = {}
    distancia = {}
    pai = {}
    Q = deque()
   
    for u in range (len(matriz)) :
        cor[u] = "Branco"
        distancia[u] = float("inf")
        pai[u] = None
    
    cor[origem] = "Cinza"
    distancia[origem] = 0
    pai[origem] = None
    
   
    Q.append(origem)
    
    while Q:
        u = Q.popleft()        
        print(f"\nVisitando:{u}")
        
        for v in range(len(matriz)):
            if matriz[u][v] == 1:
                if cor[v] == "Branco":
                    cor[v] = "Cinza"
                    print(f"Descobri {v} -> Cinza")
                    
                    distancia[v] = distancia[u] + 1
                    pai[v] = u
                    Q.append(v)
                
        cor[u] = "Preto"
        print(f"Finalizando: {u} -> Preto")
    
                
if __name__ == "__main__":
    
    grafo_matriz = [
        #   0, 1, 2, 3, 4, 5, 6, 7, 8      
           [0, 1, 1, 1, 0, 0, 0, 0, 0], #0
           [1, 0, 0, 0, 1, 0, 1, 0, 0], #1
           [1, 0, 0, 0, 0, 1, 1, 1, 0], #2
           [1, 0, 0, 0, 1, 1, 0, 0, 0], #3
           [0, 1, 0, 1, 0, 0, 0, 0, 0], #4
           [0, 0, 1, 1, 0, 0, 0, 0, 0], #5
           [0, 1, 1, 0, 0, 0, 0, 0, 1], #6
           [0, 0, 1, 0, 0, 0, 0, 0, 1], #7
           [0, 0, 0, 0, 0, 0, 1, 1, 0]  #8
    ]
        
   
    
    bsf_matriz(grafo_matriz, 1)
    
    