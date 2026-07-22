from collections import deque

def dfs_matriz(matriz):    
    cor = {}
    descoberto = {}
    finalizado = {}
    pai = {}    
    
    tempo = 0   
    
    for u in range (len(matriz)):
       cor[u] = "Branco"
       pai[u] = None
                 
    def dfs_visita(u):
        
        nonlocal tempo
        
        tempo += 1
        descoberto[u] = tempo
        cor[u] = "Cinza"
        
        print(f"Descobrindo {u} -> Cinza")
        print(f"Tempo de descoberta: {descoberto[u]}")
            
        for v in range (len(matriz)):
            if matriz[u][v] == 1:
                if cor[v] == "Branco":
                    pai[v] = u
                
                    print(f"Pai: {v} : {u}")
                    
                    dfs_visita(v)
        
        tempo += 1
        finalizado[u] = tempo
        cor[u] = "Preto"
        
        print(f"Finalizando {u} -> Preto ")
        print(f"Tempo de finalização: {finalizado[u]}")
                    
    for u in range(len(matriz)):
            if cor[u] == "Branco":
                dfs_visita(u)   
            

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
    
    dfs_matriz(grafo_matriz)
        