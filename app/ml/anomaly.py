# TEACHING: A simple anomaly detector.
# In a real system, we'd use statistical methods (Z-score, Isolation Forest).
# Here, we just check if a value changed by more than X% compared to the previous run.

class AnomalyDetector:
    def detect_change(self, old_value: int, new_value: int, threshold_percent: float = 20.0) -> bool:
        """
        Returns True if the change is significant.
        """
        if old_value == 0:
            return new_value > 0
            
        percent_change = abs(new_value - old_value) / old_value * 100
        return percent_change > threshold_percent
