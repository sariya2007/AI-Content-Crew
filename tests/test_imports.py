def test_app_files_exist():
    from pathlib import Path
    assert Path("app.py").exists()
    assert Path("main.py").exists()
