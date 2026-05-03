import numpy as np

class ImageMetrics:

    def calcular_metricas(self, imagen):
        return {
            "mean": float(np.mean(imagen)),
            "std": float(np.std(imagen)),
            "min": float(np.min(imagen)),
            "max": float(np.max(imagen))
        }