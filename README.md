# CalculatorConverter 简体中文版

本仓库基于上游项目 [donato-fiore/CalculatorConverter](https://github.com/donato-fiore/CalculatorConverter)，通过 CI 脚本应用简体中文界面翻译，并使用 GitHub Actions 在 macOS runner 上编译 DEB。

## 构建

- 推送到 `main` 会自动构建。
- 也可以在 **Actions → Build CalculatorConverter 简体中文版 → Run workflow** 手动触发。
- 构建同时生成 rootful 和 rootless 两种 DEB。
- 成品在对应工作流运行记录的 **Artifacts** 中下载。

## 本地化范围

- 单位分类、单位名称和简称（按资源文件中可识别的项目翻译）
- 单位搜索、最近使用、清除、完成
- 货币名称和汇率更新时间
- 包名称、版本和描述

## 说明

核心换算逻辑及注入目标沿用上游项目；本仓库保留上游包标识 `com.fiore.calculatorconverter`，用于覆盖安装原版。首次发布前仍需在目标设备上验证兼容性。

上游作者及原始项目版权归原作者所有。本仓库的修改仅针对简体中文界面和云端构建流程。
