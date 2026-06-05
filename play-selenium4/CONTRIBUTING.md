## 目录结构说明

一般情况下只需要修改 `testcases` 与 `pages` 两个目录内的代码即可完成大部分测试任务。

### testcases

`testcases` 为测试用例目录。所有用例都在该目录下编写。

`testcases/conftest.py` 为 pytest 的配置测试用例文件。在运行用例前会先加载该文件，主要存放一些通用的 fixture。

`testcases/test_xxx` 目录为大粒度的不同模块/功能测试分类目录。

用例的执行顺序为：

- 优先外层目录的文件，其次是嵌套目录中的文件
- 同一目录层级的文件，按文件名 ASCII 顺序
- 同一文件内，从上向下顺序执行

但在实际编码过程中应避免用例之间存在依赖顺序。若存在依赖顺序，应尽量抽象为 fixture。

### pages

`pages` 目录为 Page Object Model 的目录。封装模拟应用某个页面功能的使用过程。
`pages/common` 目录用于存放各种前端通用组件的使用过程，例如 toast 等。

`pages` 中具体一个页面（或组件）通常由两部分组成：elem 与 page（或 component）。
elem 主要封装元素定位，page（或 component）主要使用 elem 定位并模拟用户操作。

### se_helper

该目录的内容基于 seleniumbase 封装了更底层 se 操作。类似 jQuery 于原生 JS。
解决等待元素出现、等待元素消失需要手动 sleep 的问题。同时也扩展出图像识别功能。

该目录下的内容最好不使用比较新的语言特性，例如：match 语句。原因是该目录通用性较强，后续甚至可以作为一个共享库来用。

### 小结

整体思路就是 testcases 专注于用例的输入输出；pages 专注于具体功能模拟操作；se_helper 专注于解决通用操作的问题；

例如：如果前端修复了某个功能的一个 bad case 那么只需要在 testcases 中新增一个用例数据即可；
例如：如果前端新增了某个功能，那么需要先在 pages 中新增这个功能的模拟操作，再在 testcases 中新增各种用例；
例如：如果要测试拖拽上传，当前工具却暂时无法支持，那么需要扩展 se_helper 的功能以支持；

## environment.toml

主要配置自动化测试的运行环境。

### chrome-driver

主要是 driver 的配置信息

`chrome-driver.path` 手动配置 driver 的路径。

`chrome-driver.version` 控制自动下载 driver 的版本。

以上两个选项必须至少配置一个才能正常使用。且 `chrome-driver.path` 的优先级比 `chrome-driver.version` 的优先级高。
即配置 `chrome-driver.path` 将直接使用手动配置的 driver 不再尝试检查下载 driver。

以下选项仅在选择自动下载 driver 时生效。

`chrome-driver.cache-days` 自动下载的 driver 缓存有效时间，单位：天。

`chrome-driver.download-path` 自动下载的 driver 缓存位置。

`chrome-driver.download-url` 从何处自动下载 driver。默认是在国外，建议配置为国内源：`"https://registry.npmmirror.com/-/binary/chromedriver"`

`chrome-driver.latest-release-url` 从何处检查最新的 driver 版本。默认是在国外，建议配置为国内源：`"https://registry.npmmirror.com/-/binary/chromedriver/LATEST_RELEASE"`

#### chrome-driver.options

主要控制 driver 如何启动浏览器

`chrome-driver.options.argument` 浏览器启动参数，具体有哪些参考[这个列表](https://peter.sh/experiments/chromium-command-line-switches/)

`chrome-driver.experimental-option` 一些实验参数，具体有哪些不是很清楚，常用的是两个：excludeSwitches, prefs

### app

控制浏览器的路径。

`app.binary-path` 浏览器二进制文件的路径。

`debugger-address` 以 debugger 方式启动的浏览器的远程 debugger 地址。 

### cache-path

测试过程截图等内容的临时存放位置

`logs`

## 在 Docker 中运行的可行性

（在 Docker 中应该是可运行 Linux 平台 Chrome 或 Electron 的，但暂未实现）

可以参考这个 [GitHub 链接](https://github.com/SeleniumHQ/docker-selenium/blob/trunk/NodeChrome/wrap_chrome_binary)是如何将 chromium
封装进镜像中的。

## TODOs

- [ ] 拖拽上传模拟，无法模拟拖拽文件行为本身，只能通过执行 JS 模拟；
- [ ] 上传/下载的路径对话框无法操作，Driver 未对该行为进行实现。需要研发侧配合修改以覆盖自动化测试；
- [ ] 录像；
- [ ] 克隆该项目后仍需要修改大量配置才能跑起来，理想情况应该克隆下来就能跑；

## 其他参考资料

- [SeleniumBase 常见语法格式](https://seleniumbase.io/help_docs/syntax_formats/)：se_helper 的封装 sb 的思路主要参考这里
- [SeleniumBase 的 API](https://seleniumbase.io/help_docs/method_summary/)
- [Selenium in Docker](https://seleniumbase.io/integrations/docker/ReadMe/)
- [Selenium 原生 API](https://www.selenium.dev/documentation/webdriver/)
