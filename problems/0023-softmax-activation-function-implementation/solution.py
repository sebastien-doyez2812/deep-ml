import math

def softmax(scores: list[float]) -> list[float]:
  if not scores:
    return []

  max_score = max(scores)
  exp_scores = [math.exp(s - max_score) for s in scores]
  den = sum(exp_scores)

  return [float(val / den) for val in exp_scores]