import numpy as np

class Vertex:
    def __init__(self, position, normal=None, texcoord=None, color=None):
        self.position = np.array(position, dtype=np.float32)
        self.normal = np.array(normal if normal is not None else [0, 0, 0], dtype=np.float32)
        self.texcoord = np.array(texcoord if texcoord is not None else [0, 0], dtype=np.float32)
        self.color = np.array(color if color is not None else [0, 0, 0], dtype=np.float32)

    def to_array(self, justNormal=False, justTexture=False, justColor=False, withColor=False):
        # Retorna o vértice como um vetor único (útil para enviar ao VBO).
        if(justNormal):
            return np.concatenate([self.position, self.normal])
        if(justTexture):
            return np.concatenate([self.position, self.texcoord])
        if(justColor):
            return np.concatenate([self.position, self.color])
        
        if(withColor):
            return np.concatenate([self.position, self.normal, self.texcoord, self.color])
        else:
            return np.concatenate([self.position, self.normal, self.texcoord])  
  
    def __repr__(self):
        return (f"Vertex(pos={self.position}, "
                f"norm={self.normal}, "
                f"tex={self.texcoord}, "
                f"color={self.color}) \n")

    def hasNormal(self):
        return not np.all(self.normal == 0)