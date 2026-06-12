import subprocess

def test_app_runs():
    result = subprocess.run(["python", "app.py"], capture_output=True, text=True)
    assert result.returncode == 0, "App did not run successfully"

test_app_runs()
print("Test passed Successfully!")