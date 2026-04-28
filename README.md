# WageTimer

桌面端（tkinter）：在仓库根目录执行 **`python desktop/desktop_main.py`**。

测试：安装依赖 **`pip install -r desktop/deps-pytest.txt`**，在项目根目录执行 **`pytest`**。

Web（部署到 Vercel）：目录 **`web/`**。仓库根 **`package.json`** + **`vercel.json`**，`npm run build` 占位校验后 **`outputDirectory` 为 `web`**。在 Vercel **Root Directory 留空**（不要用 `web`），导入 GitHub 仓库后直接部署即可。

Python 桌面代码已放在 **`desktop/`** 子目录且根目录不再有 `requirements*.txt`，以减少被误判为 Python Serverless 项目。
