from collections import deque

def dfs_matriz(matriz, origem):
    cor = {}
    distancia = {}
    pai = {}
    
    F=[]
    
    for u in range(len(matriz)):
        cor[u] = "Branco"
        distancia[u] = float("inf")
        pai[u] = None
        
    cor[origem] = "Cinza"
    distancia[origem] = 0
    pai[origem] = None
    
    F.append(origem)
    
    while F:
        x = F.pop(-1)
        
        print(f"Visitando: {x}")
        
        for v in range(len(matriz)):
            if matriz[x][v] == 1:
                if cor[v] == "Branco":
                    cor[v] = "Cinza"
                    pai[v] = x
                    distancia[v] = distancia[x] + 1
                    
                    F.append(v)
                    
                    print(f"Descobri {v}")
                    print(f"Pai de {v}: {x}")
                    print(f"Distância de {v}: {distancia[v]}")
                    print(f"Fronteira: {F}")
        
        cor[x] = "Preto"
        print(f"Finalizando: {x} -> Preto")  
        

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
    
    origem = 1
    
    dfs_matriz(grafo_matriz, 1)  
    