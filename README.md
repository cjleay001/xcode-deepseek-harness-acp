# Xcode DeepSeek Harness ACP

在 Xcode 中使用 **DeepSeek Harness** 编写 iOS、macOS 和 Swift 应用，并按需调用 Xcode 的项目、构建、测试、模拟器、LLDB 调试与诊断工具。

## 环境要求

- macOS，以及支持自定义 ACP Agent 的 Xcode（已验证 Xcode 27.3、27.1）
- DeepSeek Harness，并已配置可用的模型与凭证
- Python 3（仅使用标准库，无需额外安装 Python 依赖）

## 安装与接入

### 方式一：插件市场

1. 打开 **DeepSeek Harness → Plugins（插件）→ 插件市场**。
2. 搜索 **Xcode ACP** 或 **Xcode DeepSeek Harness**。
3. 安装并启用 **Xcode ACP 集成**。

如果市场暂时还没有收录，可以使用下面的 GitHub 地址安装。

### 方式二：GitHub 地址

1. 打开 **DeepSeek Harness → Plugins → Add plugin**。
2. 粘贴插件仓库地址：

   ```text
   https://github.com/cjleay001/xcode-deepseek-harness-acp.git
   ```

3. 安装并启用 **Xcode ACP 集成**。

启用插件后，会初始化 ACP profile，并将 Xcode Agent 启动器和注册文件写入 `~/Library/Developer/Xcode/CodingAssistant/`。如果已有不同内容的文件，安装器会先备份。插件不会读取或修改模型凭证，也不会自动重启 Xcode。

## 在 Xcode 中开始使用

1. **完全退出并重新打开 Xcode**，仅关闭项目窗口不会重新加载 Agent。
2. 打开 **Settings → Intelligence**，在 Agent 列表中选择 **DeepSeek Harness**。
3. 新建一个会话，然后用自然语言描述任务，例如：
   - “打开当前项目，检查编译错误并修复。”
   - “列出 Scheme 和可用的模拟器，构建并运行 App。”
   - “运行当前测试计划，分析失败的测试。”
   - “启动模拟器，安装运行 App，截图并检查界面。”
   - “查看崩溃日志，定位可能的原因。”
4. 首次使用 Xcode MCP 时，只授权当前 Agent 和所需工作区，不要选择允许所有 Agent。

Agent 会根据任务自动搜索并加载相关 Xcode 工具，无需手动填写工具名称。新项目、设备操作或长时间构建可能需要先打开工作区并完成一次构建；大项目冷构建时，请先等待 `BuildProject` 完成，再安装和启动 App。

## 升级与常见问题

- **升级后看不到新工具或会话创建失败：** 将插件更新到最新版，完全退出并重新打开 Xcode，再新建 ACP 会话。旧会话不会重新加载工具目录。
- **Xcode 中没有 DeepSeek Harness：** 确认插件已安装并启用，然后重启 Xcode，检查 **Settings → Intelligence**。
- **构建或模拟器调用超时：** 先打开 `.xcodeproj` / `.xcworkspace` 并完成构建，再执行安装、运行或 UI 自动化。
- **暂时不使用：** 在 Xcode 的 Intelligence 设置中切换到其他 Agent 即可。禁用或删除 DSH 插件不会删除已写入 Xcode 的注册文件，因此 Xcode 中仍可能显示该 Agent。

实际发送给模型的代码、日志和工具结果取决于你配置的模型服务；关闭会话不等于删除本地会话、附件或 Xcode 日志。

完整工具目录、版本差异和安全说明见 [docs/XCODE_MCP.md](docs/XCODE_MCP.md)。

## License

[MIT](LICENSE)
