import math
from collections import Counter

class StatisticsModule:
    @staticmethod
    def mean(values):
        mean = sum(values) / len(values)
        return mean
    @staticmethod
    def mode(values):
        data_result = Counter()
        return data_result.most_common(1)[0][0]
    @staticmethod
    def variance(values):
        mean_variance = StatisticsModule.mean(values)
        return sum((val - mean_variance) ** 2 for val in values) / len(values)
    @staticmethod
    def square_root(values):
        square_root = math.sqrt(StatisticsModule.variance(values))
        return square_root
    @staticmethod
    def minimum_val(values):
        return min(values)
    @staticmethod
    def maximum_val(values):
        return max(values)
    