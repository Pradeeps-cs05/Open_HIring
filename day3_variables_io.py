"""
Day 3: Variables, Data Types, and Structured Input/Output
Challenge 32: Google Cloud AI Hackathon (Evonence) - Domain 1
"""
import sys


def inspect_types_and_io(student_name: str, samples: int, accuracy: float, cloud_ready: bool):
    dataset_tags = ["tabular", "classification", "baseline"]
    summary = {
        "student": student_name,
        "sample_count": samples,
        "baseline_accuracy_pct": round(accuracy * 100, 2),
        "cloud_ready": cloud_ready,
        "tags": dataset_tags,
    }

    print("=" * 55)
    print("DAY 3: VARIABLES, DATA TYPES & INPUT/OUTPUT SUMMARY")
    print("=" * 55)
    for key, val in summary.items():
        print(f"  {key:<22}: {val!r:<28} (type: {type(val).__name__})")
    print("=" * 55)


def main():
    if "--demo" in sys.argv:
        inspect_types_and_io("Pradeep S", 250, 0.864, True)
    else:
        print("Enter sample dataset baseline info (or run with --demo):")
        name = input("Student Name [Pradeep S]: ").strip() or "Pradeep S"
        samples = int(input("Dataset Row Count [250]: ").strip() or "250")
        accuracy = float(input("Baseline Accuracy (0 to 1) [0.864]: ").strip() or "0.864")
        ready_str = input("Environment Ready? (y/n) [y]: ").strip().lower() or "y"
        inspect_types_and_io(name, samples, accuracy, ready_str == "y")


if __name__ == "__main__":
    main()
