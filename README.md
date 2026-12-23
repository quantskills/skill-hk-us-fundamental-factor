<!-- LIANGSHUYUAN:BADGE:START -->
<div align="center">

[![量枢院](https://img.shields.io/static/v1?label=%E9%87%8F%E6%9E%A2%E9%99%A2&message=Quant+Pivot+Academy&color=0f172a&style=for-the-badge)](https://lsy.quant789.com/)
[![期次](https://img.shields.io/static/v1?label=%E6%9C%9F%E6%AC%A1&message=%E9%87%8F%E6%9E%A2%E9%99%A2%E4%BA%8C%E6%9C%9F&color=0e6ba8&style=for-the-badge)](https://github.com/quantskills/LiangShuYuan)
[![成员](https://img.shields.io/static/v1?label=%E9%87%8F%E6%9E%A2%E9%99%A2%E6%88%90%E5%91%98&message=%F0%9F%8D%80Julie%F0%9F%8D%80&color=d97706&style=for-the-badge)](https://lsy.quant789.com/honors)

**🏛️ 量枢院（Quant Pivot Academy）共创成果** · **量枢院二期（2026年7月）** · 编号 `JUL-38` · 作者：**🍀Julie🍀**

量枢院是 PandaAI 生态中的 AI 量化研究共建社区 · [🏛️ 量枢院官网](https://lsy.quant789.com/) · [🏆 公开荣誉榜](https://lsy.quant789.com/honors) · [📚 全部往期成果](https://github.com/quantskills/LiangShuYuan) · [🌐 三平台策略展厅](https://quantskills.github.io/LiangShuYuan/)

</div>

---
<!-- LIANGSHUYUAN:BADGE:END -->

# 港美股基本面因子技能 / HK-US Fundamental Factor Skill

一个可复现的 PandaAI 技能，用于构建、审计及验证港股与美股的标准化基本面因子面板。  
A reproducible PandaAI skill for building, auditing, and validating standardized fundamental-factor panels across Hong Kong and US equities.

本技能明确区分三个问题：股票相对本地市场的因子表现、底层数据的完整性与可靠性，以及具备历史可检验条件的子因子能否预测未来收益。  
The skill separates factor strength relative to the local market, supporting-data quality, and the forward-return behavior of historically testable subfactors.

## 核心功能 / Features

- 支持港股、美股、指定股票及全样本运行 / HK, US, selected-symbol, and full-universe support
- 分市场缩尾与标准化 / Market-specific winsorization and standardization
- 质量、价值、成长、动量及低风险因子 / Quality, value, growth, momentum, and low-risk factors
- 固定可比核心复合因子 / Fixed comparable core composite
- 成分与因子覆盖率诊断 / Component and factor coverage diagnostics
- 保留缺失值，不以零替代 / Missing values remain missing rather than being replaced with zero
- 时点与前视偏差检查 / Point-in-time and look-ahead-bias checks
- 历史成分状态、可交易性及 S4 偏差标注 / Historical membership, tradeability, and S4 bias status
- Rank IC、ICIR、分组收益、净值、回撤及换手率分析 / Rank IC, ICIR, quantile return, NAV, drawdown, and turnover analysis
- 确定性模拟模式与 API 实盘数据模式 / Deterministic mock mode and API-backed live mode
- 自动验收及独立交互式 HTML 报告 / Automated acceptance testing and self-contained interactive HTML reporting

## 因子构建 / Factor Construction

| 因子 / Factor | 示例成分 / Example components | 方向 / Direction |
|---|---|---|
| 质量 / Quality | ROE、营业利润率、应计项 / ROE, operating margin, accruals | 质量越高越好，应计项越低越好 / Higher quality; lower accruals |
| 价值 / Value | 盈利收益率、账面市值比、销售额企业价值比 / Earnings yield, book-to-price, sales-to-EV | 越高代表越便宜 / Higher is cheaper |
| 成长 / Growth | 营收增长、盈利增长 / Revenue and earnings growth | 越高越强 / Higher is stronger |
| 动量 / Momentum | 26周及52周相对收益 / 26-week and 52-week relative returns | 越高越强 / Higher is stronger |
| 低风险 / Low risk | Beta、波动率 / Beta and volatility | 越低越强 / Lower is stronger |

原始特征在各自市场内按第 5/95 百分位缩尾并标准化，港股和美股不会混合标准化。  
Raw features are winsorized at the 5th/95th percentiles and standardized within each market; HK and US securities are never standardized together.

核心复合因子为：

```text
equal_weight(value, momentum, low_risk)
```

只有三个核心因子均可用时才计算复合分；质量与成长因子作为补充诊断。  
The core composite is assigned only when all three factors are available; quality and growth remain optional diagnostics.

## 目录结构 / Repository Structure

```text
skill-hk-us-fundamental-factor/
├── SKILL.md
├── README.md
├── agents/openai.yaml
├── scripts/
│   ├── build_factors.py
│   ├── backtest.py
│   └── harness.py
├── references/
│   ├── api-map.md
│   └── runtime.md
├── outputs_mock_final/
├── outputs_sample_live/
├── outputs_full/
└── backtest_full/
```

## 环境要求 / Requirements

- Python 3.10+
- `pandas`
- `numpy`
- `pyarrow`
- 实盘 API 模式需要 / Live API mode requires `panda_data>=0.0.9,<0.1`

```bash
pip install "panda_data>=0.0.9,<0.1"
```

## 身份认证与安全 / Authentication & Security

请在仓库外配置环境变量；切勿提交真实凭据、访问令牌、`.env` 文件或私钥。  
Set credentials outside the repository. Never commit credentials, access tokens, `.env` files, or private keys.

```bash
export PANDA_DATA_USERNAME="your_username"
export PANDA_DATA_PASSWORD="your_password"
```

## 使用方法 / Usage

### 模拟数据 / Deterministic Mock Run

```bash
python scripts/build_factors.py --mode mock --market both --output-dir outputs
python scripts/harness.py --output-dir outputs
```

### 指定股票实盘数据 / Selected Live Symbols

```bash
python scripts/build_factors.py \
  --mode api --market both \
  --symbols 0700.HK,0005.HK,AAPL,MSFT \
  --start-year 2023 --end-year 2025 \
  --output-dir outputs_live

python scripts/harness.py --output-dir outputs_live
```

### 港美股全样本 / Full HK-US Universe

```bash
python scripts/build_factors.py \
  --mode api --market both --full-universe \
  --start-year 2023 --end-year 2025 \
  --output-dir outputs_full

python scripts/harness.py --output-dir outputs_full
```

### 历史价格子因子回测 / Historical Price-Subfactor Backtest

```bash
python scripts/backtest.py \
  --start-date 20240901 --end-date 20260728 \
  --output-dir backtest_full
```

如有历史成分数据，增加 `--constituent-history-csv data/constituent_history.csv`。未提供时，系统使用实际价格/交易状态作为股票池代理，并将 S4 标记为轻微幸存者偏差，而非标签泄漏。
Add `--constituent-history-csv data/constituent_history.csv` when dated membership is available. Otherwise, observed price/trade status is used as a proxy and S4 is labeled minor survivorship bias, not label leakage.

该回测只验证价格型动量/低风险子因子，不会把当前价值快照回填至历史日期。  
This backtest validates only the price-based momentum/low-risk subfactor; it never backfills the latest value snapshot into earlier dates.

## 主要产出 / Main Outputs

| 文件 / File | 说明 / Description |
|---|---|
| `fundamental_factor_panel.csv` | 原始成分、标准化因子、复合分及市场百分位 / Raw components, standardized factors, composites, and market percentiles |
| `factor_coverage.csv` | 个股成分数量与复合因子资格 / Component counts and composite eligibility |
| `quality_report.json` | 覆盖率、重复值、警告及 SDK 信息 / Coverage, duplicates, warnings, and SDK metadata |
| `harness_report.json` | 自动验收结果 / Automated acceptance-test result |
| `rank_ic_series.csv` | 月度横截面 Rank IC / Monthly cross-sectional Rank IC |
| `equity_curve.csv` | 分组收益、多头及多空净值、换手率 / Quantile returns, NAV, and turnover |
| `backtest_metrics.json` | ICIR、正 IC 比率、收益、回撤及换手率 / ICIR, positive-IC rate, return, drawdown, and turnover |
| `universe_membership.csv` | 个股首尾观察日、成分天数及股票池来源 / First/last observation, constituent days, and universe source |
| `factor-report.html` | 独立交互式研究报告 / Self-contained interactive research report |

## 全样本参考结果 / Full-Sample Reference Run

- 港美股候选证券 18,733 只 / 18,733 candidate securities
- 核心复合因子合格证券 6,518 只 / 6,518 core-composite-eligible securities
- 其中港股 2,269 只，美股 4,249 只 / 2,269 HK and 4,249 US securities
- 历史价格子因子回测使用 5,487,555 条日行情 / 5,487,555 daily-price observations

数量取决于数据源覆盖范围和运行日期，未来可能变化。  
Counts depend on source coverage and run date and may change in future releases.

## GitHub 上传说明 / GitHub Upload Notes

本仓库包含全样本原始数据、完整因子面板、历史日行情缓存、Rank IC、收益曲线及回测指标，以支持结果复核和完整复现。`.gitignore` 仅排除本地凭据、密钥、临时输出和系统缓存。  
This repository includes full-universe raw extracts, the complete factor panel, historical daily-price cache, Rank IC, equity curves, and backtest metrics for verification and reproducibility. The `.gitignore` excludes only local credentials, keys, ad-hoc outputs, and system caches.

## 研究规范 / Research Safeguards

- 明确股票池、日期、预测周期与决策场景 / Define universe, date, horizon, and decision context
- 检查输入可得性并排除未来信息 / Verify data availability and reject future information
- 报告请求、返回、合格与排除样本数 / Report requested, returned, eligible, and excluded samples
- 核查因子方向、尺度、成分及缺失值规则 / Verify direction, scaling, components, and missing-data rules
- 评估 IC、分组单调性、净值、回撤及换手率 / Evaluate IC, monotonicity, NAV, drawdown, and turnover
- 至少测试两种合理替代设定 / Test at least two reasonable alternative specifications
- 检查极端股票是否主导结果 / Inspect extreme-security dominance
- 区分有证据、弱证据及不受支持的结论 / Separate supported, weak, and unsupported claims

## 局限性 / Limitations

- PandaData SDK 不同版本可能调整字段名 / Field names may change across SDK versions
- 部分股票可能缺少成长或质量数据 / Growth or quality components may be unavailable
- 当前财务快照不得视为历史观测 / Current financial snapshots are not historical observations
- 美股日行情接口不提供复权收盘价，历史收益分析需谨慎处理公司行动 / The documented US daily endpoint lacks adjusted close, so corporate actions need care
- 百分位为市场内相对值，不应直接进行全球比较 / Percentiles are market-relative
- 本项目仅用于研究与数据处理，不构成投资建议或自动交易系统 / This project is for research and data processing, not investment advice or an automated trading system

## 许可 / License

本发行包采用 [GPL-3.0-only](LICENSE)。
Add the intended open-source license before public distribution.

## 恢复随附数据

首次使用全样本前，在仓库根目录运行 `python restore_data.py`。脚本按清单还原原始路径并校验字节长度与 SHA-256。它保留分卷，遇到同名不同内容的文件会停止。无需联网。

## 发行与维护

本发行包按 [GPL-3.0-only](LICENSE) 分发。第三方依赖和数据仍受各自条款约束。QuantSkills 发布维护者为 [abgyjaguo](https://github.com/abgyjaguo)。

[English](README.en.md) · [Cursor、Claude Code、Codex、Hermes 与 OpenClaw 加载说明](agents/portable-loader.md)
