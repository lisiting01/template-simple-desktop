# 简单桌面应用模板

基于 Python + Flet 的现代化桌面应用模板，快速构建跨平台 GUI 程序。

## 快速开始

### 1. 创建虚拟环境（推荐）

```bash
python -m venv venv
```

激活虚拟环境：

- **Windows**: `venv\Scripts\activate`
- **macOS/Linux**: `source venv/bin/activate`

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 运行应用

```bash
python main.py
```

## 项目结构

```
├── .vscode/           # VS Code 配置
│   ├── extensions.json   # 推荐插件
│   ├── settings.json     # 项目设置
│   └── launch.json       # 调试配置
├── assets/            # 资源文件
│   └── icon.png          # 应用图标
├── main.py            # 入口文件
├── requirements.txt   # Python 依赖
└── README.md          # 使用说明
```

## 打包为独立应用

使用 Flet 打包命令将应用打包为可执行文件：

```bash
flet pack main.py --name "我的应用" --icon assets/icon.png
```

打包后的文件位于 `dist/` 目录。

## 学习资源

- [Flet 官方文档](https://flet.dev/docs/)
- [Flet 控件库](https://flet.dev/docs/controls)
- [Flet 示例项目](https://github.com/flet-dev/examples)

## 许可证

MIT License
