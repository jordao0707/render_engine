import numpy as np

class Transform:
    def __init__(self, 
                 position=[0, 0, 0], 
                 rotation=[0, 0, 0], 
                 scale=[1, 1, 1]):
        self.position = np.array(position, dtype=float)
        self.rotation = np.array(rotation, dtype=float)
        self.scale = np.array(scale, dtype=float)

    def get_model_matrix(self):
        """Retorna a matriz de transformação 4x4 (Model Matrix)."""
        T = np.eye(4)
        T[:3, 3] = self.position

        # Aqui tu pode adicionar as rotações e escalas se quiser
        S = np.diag([*self.scale, 1.0])
        M = T @ S
        return M