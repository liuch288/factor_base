# Factor Base

Factor Base - 因子基础库，为量化交易系统提供核心因子计算和管理功能。

## Overview

本项目提供：

- **因子定义框架** - 统一的因子定义接口和数据结构
- **因子计算引擎** - 高效的因子计算和缓存机制
- **因子管理** - 因子注册、查询和版本管理
- **数据源适配** - 支持多种数据源接入

## Project Structure

```
factor_base/
├── factor_base/          # 核心包
│   ├── core/            # 核心数据结构
│   ├── calculator/      # 因子计算引擎
│   ├── registry/        # 因子注册管理
│   └── adapters/        # 数据源适配器
├── tests/               # 测试
└── examples/            # 示例代码
```

## Installation

```bash
pip install -e .
```

## Quick Start

```python
from factor_base import Factor, FactorRegistry

# 定义一个简单因子
class PriceFactor(Factor):
    def calculate(self, data):
        return data['close']

# 注册因子
registry = FactorRegistry()
registry.register('price', PriceFactor)
```

## AI Code Generation Example

以下示例用于测试 AI 代码生成和分析能力：

### 任务：实现一个移动平均因子

**要求：**
1. 继承 `Factor` 基类
2. 支持可配置的时间窗口
3. 处理 NaN 值
4. 提供高效的计算方法

**代码骨架：**

```python
import pandas as pd
import numpy as np
from factor_base.core import Factor

class MovingAverageFactor(Factor):
    """
    移动平均因子

    Parameters:
    -----------
    window : int
        移动平均窗口大小
    min_periods : int, optional
        最小有效数据点数
    """

    def __init__(self, window, min_periods=None):
        self.window = window
        self.min_periods = min_periods or window

    def calculate(self, data):
        """
        计算移动平均

        Parameters:
        -----------
        data : pd.DataFrame or pd.Series
            输入数据，包含 price 字段或 Series

        Returns:
        --------
        pd.Series
            移动平均值
        """
        # TODO: 实现移动平均计算逻辑
        pass
```

**请 AI 补充完整的 `calculate` 方法实现。**

## License

MIT

## Contact

- Author: Chang Liu
- Project: QuantWorkshop
