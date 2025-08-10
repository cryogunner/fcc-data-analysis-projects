import numpy as np

def calculate(numbers):

  try:
    matrix=np.array(numbers).reshape(3,3)

    def stats(function):
      flattened=float(function(matrix))
      row=function(matrix,axis=1).tolist()
      col=function(matrix,axis=0).tolist()
      return [col,row,flattened]

    return {
          'mean':stats(np.mean),
          'variance':stats(np.var),
          'standard deviation':stats(np.std),
          'max':stats(np.max),
          'min':stats(np.min),
          'sum':stats(np.sum)
      }

  except:
    raise ValueError("List must contain nine numbers.")