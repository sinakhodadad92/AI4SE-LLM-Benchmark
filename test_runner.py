import subprocess

def run_tests():
    result = subprocess.run(
        ["coverage", "run", "-m", "pytest"],
        capture_output=True,
        text=True
    )
    print(result.stdout)
    print(result.stderr)

    coverage_report = subprocess.run(
        ["coverage", "report"],
        capture_output=True,
        text=True
    )
    print(coverage_report.stdout)

if __name__ == "__main__":
    run_tests()