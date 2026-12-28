"""
Day 4: Five Conditional and Loop Exercises with Automated Verification
Challenge 32: Google Cloud AI Hackathon (Evonence) - Domain 1
"""


# Exercise 1: Model Accuracy Tier Classifier (Conditionals)
def classify_accuracy(score: float) -> str:
    if score < 0 or score > 100:
        return "Invalid"
    elif score >= 90:
        return "Production Ready"
    elif score >= 75:
        return "Good Baseline"
    elif score >= 50:
        return "Needs Tuning"
    return "Underfitting"


# Exercise 2: Prime Number Validator (Loop + Conditional)
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


# Exercise 3: Fibonacci Sequence Generator (Loop)
def fibonacci(count: int) -> list:
    if count <= 0:
        return []
    seq = [0, 1]
    while len(seq) < count:
        seq.append(seq[-1] + seq[-2])
    return seq[:count]


# Exercise 4: Sensor Anomaly Counter (Loop + Threshold Conditionals)
def count_temperature_alerts(readings: list, low: float = 15.0, high: float = 40.0) -> dict:
    alerts = {"low": 0, "normal": 0, "high": 0}
    for temp in readings:
        if temp < low:
            alerts["low"] += 1
        elif temp > high:
            alerts["high"] += 1
        else:
            alerts["normal"] += 1
    return alerts


# Exercise 5: Dataset Numeric Summary Without Built-in Stats (Loop)
def summarize_dataset(values: list) -> dict:
    if not values:
        return {"count": 0, "min": None, "max": None, "mean": None}
    mn = mx = values[0]
    total = 0.0
    for v in values:
        if v < mn:
            mn = v
        if v > mx:
            mx = v
        total += v
    return {
        "count": len(values),
        "min": mn,
        "max": mx,
        "mean": round(total / len(values), 2),
    }


def run_tests():
    print("=" * 60)
    print("DAY 4: FIVE CONDITIONAL & LOOP EXERCISES - TEST REPORT")
    print("=" * 60)

    # Test 1
    assert classify_accuracy(93.5) == "Production Ready"
    assert classify_accuracy(78.0) == "Good Baseline"
    assert classify_accuracy(42.0) == "Underfitting"
    print("[PASS] Exercise 1 - Accuracy Tier Classifier")

    # Test 2
    assert is_prime(2) is True and is_prime(29) is True
    assert is_prime(1) is False and is_prime(25) is False
    print("[PASS] Exercise 2 - Prime Number Validator")

    # Test 3
    assert fibonacci(7) == [0, 1, 1, 2, 3, 5, 8]
    assert fibonacci(1) == [0]
    print("[PASS] Exercise 3 - Fibonacci Sequence Generator")

    # Test 4
    sample_temps = [12.5, 22.0, 29.4, 41.2, 45.0, 18.0]
    assert count_temperature_alerts(sample_temps) == {"low": 1, "normal": 3, "high": 2}
    print("[PASS] Exercise 4 - Sensor Temperature Alert Counter")

    # Test 5
    stats = summarize_dataset([10, 25, 18, 42, 30])
    assert stats == {"count": 5, "min": 10, "max": 42, "mean": 25.0}
    print(f"[PASS] Exercise 5 - Dataset Numeric Summary -> {stats}")

    print("-" * 60)
    print("ALL 5 EXERCISES PASSED SUCCESSFULLY!")
    print("=" * 60)


if __name__ == "__main__":
    run_tests()
