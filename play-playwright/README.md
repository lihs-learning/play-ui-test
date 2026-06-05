# play-playwright

基于 [Playwright](https://playwright.dev/) 的浏览器自动化测试演示。

## 项目结构

```
play-playwright/
└── packages/
    ├── pw-helper/          # 核心工具库，封装 Playwright 浏览器操作
    └── pw-demo/            # CLI 示例应用，依赖 pw-helper
```

## 安装

```bash
uv sync --group dev
```

## 运行

```bash
uv run pw-demo
```

## 安装浏览器

目前仅支持 Chrome。

方式一，指定可执行文件路径：
```bash
PW_BROWSER_PATH='/path/to/chrome' uv run pw-demo
```

方式二，使用 Playwright 内置 Chromium：
```bash
uv run playwright install
```

## 环境变量

- `PW_BROWSER_PATH`：Chrome 可执行文件路径
- `PW_HEADLESS`：是否无头模式，默认 `True`
