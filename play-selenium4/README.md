## 环境准备

要求 Python >= 3.12，主要是使用了标准库中的 `tomllib`，以及在测试用例部分使用到了比较新的特性，例如：`match` 语句、`|` 类型提示。

*创建虚拟环境并安装依赖（首次）*

```
uv sync
```

激活虚拟环境：`source .venv/bin/activate`（macOS/Linux）或 `.venv\Scripts\activate`（Windows）。

*设置启动位置*

调整 environment.toml 中的

- download-path：webdriver 的下载位置
- binary-path：Chrome 或 Electron 的可执行文件位置
- cache-path：测试过程截图等内容的临时存放位置

## 启动测试

环境变量：

| 名称           | 是否必要 | 说明                          |
|--------------|------|-----------------------------|
| AUTO_CLEANUP | 否    | 是否自动清理测试过程中产生的临时文件。默认 true。 |

```shell
# 执行测试
uv run pytest --alluredir=alluredir
# 生成报告放入 report 目录
allure generate alluredir -o report --clean
```

单执行某些用例：

```shell
uv run pytest -k some_name --alluredir=alluredir
```

允许用例中的 print 输出：

```shell
uv run pytest -s --alluredir=alluredir
```
