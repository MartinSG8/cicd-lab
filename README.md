# cicd-lab

Tiny FastAPI app used as the target for CI/CD study labs.

```bash
python -m venv .venv
. .venv/Scripts/activate   # Windows Git Bash; PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt -r requirements-dev.txt
ruff check .
pytest --cov=app
uvicorn app.main:app --reload
```
![ci](https://github.com/MartinSG8/cicd-lab/actions/workflows/ci.yml/badge.svg)

